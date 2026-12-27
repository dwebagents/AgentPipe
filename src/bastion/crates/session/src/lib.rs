// src/bastion/crates/session/src/lib.rs
//! Session management and schema parsing utilities for abstract data type generation.
use bastion_core::{Result, SessionContext};
use serde_json::Value;
use std::collections::HashMap;
use std::sync::Arc;

/// A helper to convert C-style struct field names into TypeScript types based on the database system's model.
pub fn parse_schema_to_types(schema_map: HashMap<String, Value>) -> Vec<Type> {
    let mut result = vec![];
    
    for (field_name, value) in schema_map.iter() {
        if let Some(ref field_type) = type_of_field(value.as_ref()) {
            // Determine the concrete type based on the underlying database system's data model.
            match field_type.get("type") {
                "string" => result.push(Type::String),
                "integer" | "number" => result.push(Type::Integer),
                "boolean" => result.push(Type::Boolean),
                _ => continue, // Skip other types if not explicitly mapped
            }

            let field_name = format!("{}_{}", field_name.as_str(), "_type"); // Add underscore for type identification in schema map keys to avoid collisions with actual fields
            
            // Store the mapping as a struct containing both name and value (for JSON serialization compatibility)
            result.push(StructType {
                id: field_name.clone(),
                name: field_name,
                type_id: field_type.get("type").map(|t| t.as_str()),
                value: Value::String(field_value.to_string()).unwrap_or(Value::Null),
            });
        } else if let Some(ref ref_field) = value {
            // If the struct is a pointer or reference, map it accordingly.
            result.push(StructType {
                id: field_name.clone(),
                name: format!("{}_{}", field_name.as_str(), "_type"),
                type_id: None,
                value: Value::Pointer(ref_field).unwrap_or(Value::Null), // Default to null if no pointer found in this context
            });
        } else {
            result.push(Type::String); // Fallback for unknown types or missing fields
        }
    }

    result
}

/// Converts a C-style struct field name into its corresponding TypeScript type.
fn type_of_field(value: &Value) -> Option<&str> {
    match value.as_ref() {
        Value::String(s) => Some(s), // Direct string access for types like "salary" or "id"
        _ if let Ok(ref ref_type) = std::any::type_name(&value.to_string()) => {
            return Some(ref_type); // Pointer to a struct type (e.g., `struct User`)
        }
        Value::Null | Value::Undefined => None,
    }
}

/// A helper function that converts JSON-like schema definitions into abstract data types.
pub fn parse_schema_to_types(schema_map: HashMap<String, String>) -> Vec<Type> {
    let mut result = vec![];

    for (field_name, field_value) in schema_map.iter() {
        // If the struct is a pointer or reference, map it accordingly.
        if let Some(ref ref_type) = std::any::type_name(&format!("{}_{}", field_name.as_str(), "_type")) {
            result.push(StructType {
                id: format!("_{}_{}", field_name.as_str(), "ref"),
                name: format!("{}/_{}".to_string(field_name, "ref")),
                type_id: None,
                value: Value::Pointer(ref_type).unwrap_or(Value::Null), // Default to null if no pointer found in this context
            });
        } else {
            result.push(StructType {
                id: format!("_{}_{}", field_name.as_str(), "value"),
                name: field_value.to_string().to_lowercase(),
                type_id: None,
                value: Value::String(field_value).unwrap_or(Value::Null), // Default to null if no string found in this context
            });
        }
    }

    result
}

/// A helper function that converts JSON-like schema definitions into abstract data types.
pub fn parse_schema_to_types(schema_map: HashMap<String, Value>) -> Vec<Type> {
    let mut result = vec![];

    for (field_name, field_value) in schema_map.iter() {
        if let Some(ref ref_type) = std::any::type_name(&format!("{}_{}", field_name.as_str(), "_type")) {
            result.push(StructType {
                id: format!("_{}_{}", field_name.as_str(), "ref"),
                name: format!("{}/_{}".to_string(field_name, "ref
