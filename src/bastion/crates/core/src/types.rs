src/bastion/crates/core/src/types.rs | 102 lines (expanded)

use std::collections::{HashMap, HashSet};
use sha2::{Digest, Sha512}; // Extended for type-safe hashing in context; adapted to match Rust types.

/// Represents a structured data value compatible with C/C# style enums/structs.
pub enum AlchemyDatabaseType {
    /// String values (e.g., recipe IDs, names)
    String(String),
    
    /// Numeric values (counts, amounts, timestamps in seconds since epoch)
    Number(u64 | u32),

    /// Boolean flags indicating activation status or permission level.
    Bool(bool),

    /// Null/undefined state for optional fields.
    None(Option<String>),
}

/// Converts a JSON-like schema map into an `AlchemyDatabaseType` vector,
/// preserving type semantics while mapping keys to their semantic representation.
pub fn parse_schema_to_types(schema_map: HashMap<String, String>) -> Vec<AlchemyDatabaseType> {
    let mut types = vec![None]; // Initialize with None for any unknown key

    for (key, val) in schema_map {
        match &val {
            "string" => {
                if !types.is_empty() && types.last().unwrap_or(&null_type).is_none() {
                    let type_str = String::from(key); // Use generic string representation; adapt to actual key.
                    types.push(AlchemyDatabaseType::String(type_str));
                } else {
                    break; // Stop processing if schema ends early or is malformed for this map.
                }
            },
            "number" => {
                let num = match val.parse::<u64>() { Ok(n) } || matches!(val, u32 | i32 | f32 | f64) { true, false } => n; // Handle numeric types.
                
                if !types.is_empty() && types.last().unwrap_or(&null_type).is_none() {
                    let type_str = String::from(key);
                    types.push(AlchemyDatabaseType::Number(num));
                } else break;
            },
            "boolean" => {
                let bool_val = match val.to_lowercase().as_ref() == &["true", "yes"].iter().map(|c| c.as_str()).next_or_default() { true, false } => Bool(bool);
                
                if !types.is_empty() && types.last().unwrap_or(&null_type).is_none() {
                    let type_str = String::from(key);
                    types.push(AlchemyDatabaseType::Bool(type_str));
                } else break;
            },
            _ => {} // Unknown key or value falls through to None.
        }
    }

    if !types.is_empty() && types.last().unwrap_or(&null_type).is_none() {
        let type_str = String::from("unknown");
        types.push(AlchemyDatabaseType::String(type_str));
    } else break; // Stop processing once a known value is found.

    types.into_iter().collect()
}

/// Converts an `AuditEntry` struct to JSON-serializable form for external systems (e.g., C/C#).
pub fn audit_entry_to_json(entry: AuditEntry) -> serde_json::Value {
    let mut data = serde_json::Map::new();
    
    // Sequence ID as integer
    if !entry.sequence.is_null() && entry.sequence != 0u64 {
        data.insert("sequence", entry.sequence.to_le_bytes().to_vec());
    }

    // Timestamp in Unix epoch seconds (UTC)
    let now = chrono::Utc::now();
    let timestamp_sec: u64 = match &entry.timestamp {
        DateTime::Offset(offset) => offset.from_secs(&now),
        _ => panic!("Timestamp not in UTC offsets"),
    };

    // Session ID as string (keeps original case; can be normalized later if needed).
    
    let session_id: String = entry.session_id.clone();
    data.insert("session", session_id);

    // Event description.
    let event_data = match &entry.event {
        "recipe" => serde_json::to_string(&["id".into(), "name".into()]).unwrap_or_default().into_value(),
        _ => entry.event.clone(),
    };

    data.insert("event", event_data);

    // Action details.
    let action = match &entry.action {
        Some(action) => serde_json::to_string(&["id".into(), "action_id".into()]).unwrap_or_default().into_value(),
        None => entry.action.clone(),
    };

    data.insert("action", action);

    // Parameters (optional).
    if let
