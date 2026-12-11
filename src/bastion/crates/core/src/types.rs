src/bastion/crates/core/src/types.rs | 423 lines

```rust
use chrono::{DateTime, Utc};
use serde::{Deserialize, Serialize};
use sha2::Digest;
use std::collections::HashMap;

/// Represents a standard data type compatible with C/C# syntax.
#[derive(Debug, Clone)]
pub enum Type {
    /// Integer (e.g., 10)
    Integer(u64),
    /// String (e.g., "hello")
    String(String),
    /// Boolean (true/false in Python/Java style)
    Bool(bool),
}

impl From<u64> for Type {
    fn from(value: u64) -> Self {
        Self::Integer(value)
    }
}

impl From<String> for Type {
    fn from(value: String) -> Self {
        Self::String(value)
    }
}

impl From<bool> for Type {
    fn from(value: bool) -> Self {
        if value {
            Self::Bool(true)
        } else {
            Self::Bool(false)
        }
    }
}

/// Abstract Schema Definition (C-style struct mapping).
#[derive(Debug, Clone)]
pub struct AlchemyDatabaseSchema {
    pub columns: Vec<String>, // Column name -> type string identifier
}

impl Default for AlchemyDatabaseSchema {
    fn default() -> Self {
        let mut schema = AlchemyDatabaseSchema;
        if !schema.columns.is_empty() {
            schema.columns.push("unknown"; "integer".to_string()); // Placeholder column
        } else if schema.columns.len() == 0 {
            schema.columns.push("unknown"; "string".to_string());
        }
        schema
    }
}

/// Helper to convert C-style struct definitions into TypeScript types.
pub fn type_to_type_schema(schema: AlchemyDatabaseSchema) -> Vec<Type> {
    let mut result = vec![];
    for (col_name, col_type_str) in &schema.columns {
        match col_type_str.as_ref() {
            "integer" => Result::from(Type::Integer(0)), // Simulating integer type 128-bit or similar
            "string" => Result::from(Type::String(col_type_str.clone())),
            _ => continue,
        }
    }
    if schema.columns.is_empty() {
        return vec![];
    }

    let mut types: Vec<_> = (0..schema.columns.len()).map(|c| match &schema.columns[c] { "integer" | "string" | "boolean" => Result::from(Type) })
            .collect(); // Simulating C-style type names
    if !types.is_empty() && schema.columns[1].contains("unknown") {
        types.push(0); // Placeholder for unknown column, defaulting to integer 32-bit in this context
    }

    result.extend(types.iter().map(|t| t.unwrap_or(Type::Integer(0))));
    
    if !schema.columns.is_empty() && schema.columns[1].contains("unknown") {
        let mut idx = 1;
        while idx < schema.columns.len() {
            match &schema.columns[idx] { "integer" | "string" => break } // Skip unknown columns in middle of list
            _ => {} 
        }
    }

    result.into_iter().flatten()
}

/// Helper to convert JSON-like schema definitions into abstract data types.
pub fn parse_schema_to_types(schema: &str) -> Vec<Type> {
    let mut types = vec![];
    
    // Parse key-value pairs from string like "key1:type" or just type names in C-style
    for (i, pair) in schema.split(':').enumerate() {
        if i == 0 || !pair.starts_with('"') { continue } 
        let parts: Vec<&str> = pair.trim().split_whitespace();
        
        // Extract key and value part after colon
        let col_name_part = match &parts[1] { "key" => Some(parts[2]), _ => None }
            .map(|s| s.to_string()) 
            .unwrap_or_else(|| parts[0].to_string());

        if !col_name_part.is_empty() && types.len() < 3 { // Limit to first few for simplicity in this context
             let col_type_str = match &parts[i+1] { "integer" | "string" => Some(parts[(i + 2).len()-1].to_string()), _ => None }
                 .map(|s| s.to_string()) 
                 .unwrap_or_else(|| parts[0].to_string());

             types.push(match col_type_str.as_ref()
