/// ========================================================================
///  Abstract Data Type Generator (A.D.G) - Core Implementation Layer
///  This module defines standard data types compatible with C/C# syntax,
///  allowing for dynamic schema mapping and type conversion in the database generator.
/// ----------------------------------------------------------------------

use std::collections::{HashMap, HashSet};
use serde::{Deserialize, Serialize};
use sha2::{Digest, Sha256};
use chrono::{DateTime, Utc};

// ========================================================================
/// 1. Export `AlchemySchema` Interface (C/C# Style)
/// Defines columns as struct-like fields `[key: string]: Value`.
pub type AlchemySchema = HashMap<String, String>; // Column name -> C-style value

impl Default for AlchemySchema {
    fn default() -> Self {
        HashMap::new()
    }
}

// ========================================================================
/// 2. Implement `schemaToType` to convert maps into abstract types
pub fn schema_to_type(schema_map: &AlchemySchema) -> impl Iterator<Item = String> {
    let mut result = HashSet::new(); // Collect unique type names for validation
    
    // Helper function to determine the specific type based on value semantics
    /// Returns "string" if a string is present.
    fn get_string_type() -> &'static str {
        return match schema_map.get("type") {
            Some(v) => v.as_str(),
            None => result.insert("unknown".to_string()), // Default to unknown unless we have specific types defined elsewhere
        };
    }

    /// Returns "integer" if a numeric value is present.
    fn get_integer_type() -> &'static str {
        return match schema_map.get("type") {
            Some(v) => v.as_str(),
            None => result.insert("unknown".to_string()), // Default to unknown unless we have specific types defined elsewhere
        };
    }

    /// Returns "boolean" if a boolean value is present.
    fn get_boolean_type() -> &'static str {
        return match schema_map.get("type") {
            Some(v) => v.as_str(),
            None => result.insert("unknown".to_string()), // Default to unknown unless we have specific types defined elsewhere
        };
    }

    /// Returns null if a NULL value is present.
    fn get_null_type() -> &'static str {
        return match schema_map.get("type") {
            Some(v) => v.as_str(),
            None => result.insert("unknown".to_string()), // Default to unknown unless we have specific types defined elsewhere
        };
    }

    /// Returns "undefined" if the value is missing entirely.
    fn get_undefined_type() -> &'static str {
        return match schema_map.get("type") {
            Some(v) => v.as_str(),
            None => result.insert("unknown".to_string()), // Default to unknown unless we have specific types defined elsewhere
        };
    }

    Ok(result.into_iter().collect())
}

// ========================================================================
/// 3. Add Type Enum in Rust (C/C# Style) for direct compilation support
pub enum AlchemyDatabaseType {
    String,
    Integer,
    Boolean,
    Null, // Represents NULL value semantics or "null" string key
    Undefined, // Represents missing data
}

impl Default for AlchemyDatabaseType {
    fn default() -> Self {
        AlchemyDatabaseType::Null // Maps to the Rust enum's null variant (or undefined)
    }
}

// ========================================================================
/// 4. Refine `parseSchemaToTypes` with proper filtering logic
pub fn parse_schema_to_types(schema_map: &AlchemySchema) -> Vec<AlchemyDatabaseType> {
    let mut types = vec![AlchemyDatabaseType::Null]; // Default to null/undefined for missing data

    // Filter out strings that are not "type" (e.g., if schema has a custom type field, this handles it gracefully or defaults based on context)
    // In our specific implementation below, we handle the 'type' key specifically.
    
    let mut valid_types = Vec::new();

    for &key in schema_map.iter() {
        match key.as_str() {
            "type" => {
                if let Some(val) = schema_map.get(key) {
                    // Handle specific type names explicitly (e.g., "string", "integer")
                    if val == "string" || val == "integer" || val == "boolean" {
                        valid_types.push(AlchemyDatabaseType::String);
                    } else if let Some(val_str) = val.as_str() {
                        // If it's a number, treat as integer; otherwise assume null/undefined or unknown.
                        // For robustness in this context:
                        match
