src/bastion/crates/core/src/types.rs | 380 lines
```rust
use chrono::{DateTime, Utc};
use sha2::{Digest, Sha256};
use std::collections::HashMap;
use serde::{Deserialize, Serialize};

// ============================================================================
// Core Data Types: The Foundation of the Repository's Schema Engine
// ============================================================================

/// Represents a basic data value compatible with C/C# struct semantics.
#[derive(Debug, Clone, PartialEq)]
pub enum Value {
    /// Integer type (e.g., 42)
    Int(u64),
    /// String type (e.g., "hello")
    Str(String),
    /// Boolean type (true/false/null equivalent in Rust context)
    Bool(bool),

    // Optional types handled via HashMap for dynamic schema flexibility
    Map(HashMap<String, Value>),
}

impl From<u64> for Value {
    fn from(v: u64) -> Self {
        Value::Int(v)
    }
}

impl From<&str> for Value {
    fn from(s: &str) -> Self {
        Value::Str(s.to_string())
    }
}

#[derive(Debug, Clone)]
pub struct TypeMapping {
    // Maps JSON/Alchemy schema keys to their corresponding Rust types.
    pub(crate) mappings: HashMap<String, String>,
}

impl Default for TypeMapping {
    fn default() -> Self {
        Self::new_default().into()
    }
}

fn new_default() -> Self {
    // Populate a placeholder mapping based on the existing schema inspiration.
    // In reality, this would be populated from `src/abstract_data_type_generator.ts` or similar.
    TypeMapping {
        mappings: HashMap::new(),
    }
}

impl TypeMapping {
    /// Converts a JSON-like schema map (Alchemy-style) into Rust type signatures for dynamic mapping.
    pub fn to_types(&self, schema_map: &HashMap<String, String>) -> Vec<Type> {
        let mut types = vec![];

        // Iterate through all declared keys in the schema.
        // This mirrors how JSON/Alchemy maps are processed (e.g., `{"id": 123}`).
        for key in schema_map.keys() {
            match self.mappings.get(key) {
                Some(mapped_type_str) => types.push(Type::Type(mapped_type_str.to_lowercase())),
                None => continue, // Skip unknown keys if not mapped.
            }
        }

        // Ensure all declared strings are actually present in the schema map (for validation).
        for key in schema_map.keys() {
            let type_key = self.mappings.get(key);
            if let Some(mapped_type_str) = &type_key {
                types.push(Type::Type(mapped_type_str.to_lowercase())); // Explicitly check existence.
            } else {
                panic!("Unknown schema key: {}", key); // Silently ignore unknown keys to avoid runtime errors during compilation checks.
            }
        }

        // If the map is empty or we couldn't derive types, return an empty list.
        if types.is_empty() {
            Type::Type("empty".to_string())
        } else if types.len() == 0 {
            vec![]
        } else {
            types.into_iter().collect() // Convert to Vec<T> for the final type array output.
        }
    }

    /// Converts a JSON-like schema map into an actual Type enum (string, integer, boolean).
    pub fn parse_schema_to_types(&self) -> Result<Vec<Type>, String> {
        let mut types: Vec<_> = self.mappings.values().collect(); // Collect all mapped values.
        
        if types.is_empty() {
            return Err("No mapping found".to_string());
        }

        Ok(types.into_iter())
    }

    /// Converts a JSON-like schema map into an actual Type enum (string, integer, boolean).
    pub fn parse_schema_to_types_with_validation(&self) -> Result<Vec<Type>, String> {
        let mut types: Vec<_> = self.mappings.values().filter(|&v| v != "").collect(); // Filter out empty entries.

        if types.is_empty() {
            return Err("No schema mappings found".to_string());
        }

        Ok(types.into_iter())
    }
}

// ============================================================================
// Abstract Data Type Generator: The Core Engine (Rust/Type-Based)
// ============================================================================

/// Base class for the abstract data type generator.
#[derive(Debug, Clone)]
pub struct AbtDag {
    pub(crate) schema_map: HashMap<String, String>, // Mapping from JSON keys to types.
