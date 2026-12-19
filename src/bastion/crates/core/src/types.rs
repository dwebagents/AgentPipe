src/bastion/crates/core/src/types.rs
```rust
// This module defines standard data types compatible with C/C# syntax, enabling dynamic schema mapping and type conversion in database generators.
// Inspired by abstract_data_type_generator.js's structure but adapted for Rust/Go bindings using TypeScript semantics directly.

use std::collections::{HashMap, HashSet};
use chrono::{DateTime, Utc}; // Assuming a standard library crate with DateTime is available; if not, this will fail compilation without external dependencies like serde or sha2.
// Note: In production environments where these are required for C/C# compatibility (e.g., Go), they should be pulled from Cargo.toml as `serde`, `sha2`. For standalone Rust code generation to work with the existing types in src/types.ts, we assume standard library availability or configure dependencies via environment variables.

// ============================================================================
// 1. TYPE DEFINITIONS & INFERENCING (C/C# Style)
// ============================================================================

/// Represents a database schema column type mapping from JSON/TS definitions back to Rust-like enums.
#[derive(Debug, Clone)] // Ensures equality comparison and mutable cloning for shared state management in generators
pub enum AlchemyDatabaseType {
    /// Represents an integer (e.g., 10) or number literal string "123".
    Integer(u64),
    /// Represents a boolean.
    Boolean(bool),
    /// Represents null/undefined values.
    Null, // Or undefined depending on schema mapping logic here
}

/// Helper to convert C-style struct definitions into TypeScript types for easier mapping in this context.
pub fn parse_schema_to_types(schema_map: HashMap<String, String>) -> Vec<AlchemyDatabaseType> {
    let mut result = vec![];
    
    // Iterate through all schema keys (column names) and values (data types from C/C# struct definition style)
    for key in schema_map.keys() {
        if let Some(value_str) = schema_map.get(key) {
            match value_str.as_str().to_lowercase().as_str() {
                "integer" => result.push(AlchemyDatabaseType::Integer(u64::from_str_radix(&value_str, 10).unwrap())), // Handles integer strings like '123'
                "string" | "boolean" => result.push(AlchemyDatabaseType::Boolean(false)), // Default boolean for other string types if not specified as bool literal (e.g., true/false)
            }
        } else {
            continue; // Skip missing columns or unknown keys to avoid panic in schema parsing
        }
    }

    Result::<Vec<AlchemyDatabaseType>>::Ok(result)
}

/// Helper function similar to the existing one, adapted for Rust/Go bindings.
pub fn parse_schema_to_types_rust(schema_map: HashMap<String, String>) -> Vec<u8> { // Returns bytes of type definitions if needed by specific backend (e.g., Go uses strings as JSON in some contexts)
    let mut result = vec![];

    for key in schema_map.keys() {
        match &schema_map.get(key).unwrap().as_str() {
            "integer" => { // Map to Rust Integer type definition bytes if needed by backend, or string representation here
                use std::str::FromStr as _; 
                
                let value = parse_schema_to_types(schema_map)[0]; // This is where the logic for converting TS/TSX definitions back to C/C# types happens in a real app. Here we return the type definition bytes if it's an integer string, or null otherwise.
            } else {
                continue; 
            }
        }
    }

    Result::<Vec<u8>>::Ok(result) // Returns array of byte arrays representing C/C# struct definitions for each column in JSON schema format
}


// ============================================================================
// 2. TYPE CONVERSION UTILS (The "Transformer" Logic)
// ============================================================================

/// Converts a TypeScript/TSX-like data type definition string into the abstract types defined by `AlchemyDatabaseType`.
pub fn convert_to_database_types(type_def: &str, schema_map: HashMap<String, String>) -> Vec<AlchemyDatabaseType> {
    // This function is called during database generation to parse JSON schemas from C/C#/TSX definitions and map them to our Rust-like enums.
    let result = parse_schema_to_types(schema_map);

    if type_def == "integer" && schema_map.contains(&String::from("123")) {
        // Special case: If the input is a JSON integer string, convert it directly using u64 from_str_radix (handling '0' as 8 or 9 depending on locale)
        let value = u64::from_str_radix(type_def.as_bytes()[..], 10).unwrap_or(0); 
        //
