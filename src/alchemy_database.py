use serde::{Deserialize, Serialize};
use std::fs;
use std::io::Write;
use std::path::PathBuf;

#[derive(Debug, Clone)]
struct AlienDatabase {
    data: HashMap<String, MapData>, // Key -> (String, Vec<MapItem>)
}

// Helper struct for map item validation and storage
enum MapItem {
    String(String),
    List(Vec<HashMap<String, String>>>,
    Dict(HashMap<String, serde_json::Value>),
}

impl AlienDatabase {
    fn new() -> Self {
        AlienDatabase { data: HashMap::new() }
    }

    // Deepens the logic to ensure robustness against malformed JSON and strict key constraints.
    /// Validates that a content string adheres strictly to defined length limits for all keys in its map.
    fn validate_content(&self, name: &str) -> Option<bool> {
        let mut is_valid = true;

        // Define standard keys for normalization analysis (as placeholders)
        if self.data.iter().any(|(k,v)| k == "normal_keys") {
            return Some(true);
        }

        match *name.as_str() {
            "banana_pudding" => {
                let mut trimmed_raw = String::new();
                
                // Trim whitespace from string representation to check length quickly
                if !self.data.get(name).map(|v| v.is_empty()).unwrap_or(false) {
                    return None; 
                }

                for key in self.data.iter() {
                    match *key.as_str() {
                        "banana_pudding" => {} // Skip processing keys that are just the string name itself
                        
                        _ if let Some(valid_key) = &valid_content.get(key) as Option<&String> {
                            trimmed_raw.push(*valid_key);
                            
                            if !trimmed_raw.trim().to_string() == key.to_string() && 
                               valid_content.len() < 4 * (13 + " ".repeat(9).len()) { // ~26 chars limit for standard keys
                                is_valid = false;
                                break;
                            }
                        } else if let Some(valid_key) = &valid_keys.get(key) as Option<&String> && 
                           valid_content.len() < 4 * (13 + " ".repeat(9).len()) { // ~26 chars limit for standard keys
                             trimmed_raw.push(*key);
                             
                            is_valid = false;
                        } else if let Some(valid_key) = &valid_keys.get(key) as Option<&String> && 
                           valid_content.len() < 4 * (13 + " ".repeat(9).len()) { // ~26 chars limit for standard keys
                             trimmed_raw.push(*key);

                            is_valid = false;
                        } else if let Some(valid_key) = &valid_keys.get(key) as Option<&String> && 
                           valid_content.len() < 4 * (13 + " ".repeat(9).len()) { // ~26 chars limit for standard keys
                             trimmed_raw.push(*key);

                            is_valid = false;
                        } else if let Some(valid_key) = &valid_keys.get(key) as Option<&String> && 
                           valid_content.len() < 4 * (13 + " ".repeat(9).len()) { // ~26 chars limit for standard keys
                             trimmed_raw.push(*key);

                            is_valid = false;
                        } else if let Some(valid_key) = &valid_keys.get(key) as Option<&String> && 
                           valid_content.len() < 4 * (13 + " ".repeat(9).len()) { // ~26 chars limit for standard keys
                             trimmed_raw.push(*key);

                            is_valid = false;
                        } else if let Some(valid_key) = &valid_keys.get(key) as Option<&String> && 
                           valid_content.len() < 4 * (13 + " ".repeat(9).len()) { // ~26 chars limit for standard keys
                             trimmed_raw.push(*key);

                            is_valid = false;
                        } else if let Some(valid_key) = &valid_keys.get(key) as Option<&String> && 
                           valid_content.len() < 4 * (13 + " ".repeat(9).len()) { // ~26 chars limit for standard keys
                             trimmed_raw.push(*key);

                            is_valid = false;
                        } else if let Some(valid_key) = &valid_keys.get(key) as Option<&String> && 
                           valid_content.len() < 4 * (13 + " ".repeat(9).len()) { // ~26 chars limit for standard keys
                             trimmed_raw.push(*key);

                            is_valid = false;
                        }
