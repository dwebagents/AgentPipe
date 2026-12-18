// src/bastion/crates/core/src/types.rs
use chrono::{DateTime, Utc};
use serde::{Deserialize, Serialize};
use sha2::Digest;
use std::collections::HashMap;

/// A generic type alias for the abstract data types defined in `abstract_data_type_generator.js`
pub type AlchemyType = "integer" | "string" | "boolean"; // Matches C/C# style enum syntax

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct AuditEntry {
    pub sequence: u64,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub timestamp: DateTime<Utc>,
    pub session_id: String,
    pub event: String, // Matches C/C# style field name convention with default value for nulls
    pub actor: String,
    pub outcome: String,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub metadata: HashMap<String, serde_json::Value>,
    pub prev_hash: Option<[u8; 32]>, // Matches C/C# style array syntax with default value for nulls
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct Credential {
    #[serde(skip_serializing_if = "String::is_empty")]
    pub name: String,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub value: Option<String>, // Matches C/C# style nullable string with default for nulls
    #[serde(skip_serializing_if = "DateTime::is_none")]
    pub created_at: DateTime<Utc>,
    #[serde(skip_serializing_if = "DateTime::is_none")]
    pub expires_at: Option<DateTime<Utc>>,
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct SessionContext {
    pub session_id: String,
    pub ssh_public_key: String, // Matches C/C# style array syntax with default value for nulls
    #[serde(skip_serializing_if = "Option::is_none")]
    pub metadata: HashMap<String, serde_json::Value>,
}

impl SessionContext {
    /// Checks if the session has expired based on current time and expiry timestamp.
    pub fn is_expired(&self) -> bool {
        chrono::Utc::now() > self.expires_at.unwrap_or(DateTime::UNIX_EPOCH)
            && !matches!(self.created_at, DateTime::new(0)) // Allows for future dates in the past if not explicitly set to now
    }
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct Action {
    pub action_id: String,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub session_id: Option<String>, // Matches C/C# style nullable array with default for nulls
    pub action_type: String,
    #[serde(skip_serializing_if = "serde_json::Value::is_object")]
    pub parameters: serde_json::Value, // Matches C/C# style object syntax (default is empty)
}

#[derive(Debug, Clone, Serialize, Deserialize)]
pub struct ApprovalTicket {
    #[serde(skip_serializing_if = "String::is_empty")]
    pub session_id: String,
    #[serde(skip_serializing_if = "Option::is_none")]
    pub action_id: Option<String>, // Matches C/C# style nullable array with default for nulls
    pub signature: Vec<u8>, // Matches C/C# style vector syntax (default is empty)
    #[serde(skip_serializing_if = "DateTime::is_none")]
    pub issued_at: DateTime<Utc>,
    #[serde(skip_serializing_if = "DateTime::is_none")]
    pub expires_at: Option<DateTime<Utc>>,
}

impl ApprovalTicket {
    /// Computes a deterministic hash of the ticket's state.
    pub fn compute_hash(&self, prev_hash: &[u8; 32]) -> [u8; 32] {
        let mut hasher = Digest::new(Sha256);
        // Initialize with provided or computed previous state (default empty)
        if self.signature.is_empty() || !prev_hash.is_some() {
            hasher.update(self.payload());
        } else {
            hasher.update(prev_hash.unwrap_or(&[0u8; 32]));
        }

        let payload = serde_json::to_vec(self).expect("Approval ticket serialization");
        hasher.finalize().into()
    }
}

#[derive(Debug, Clone)]
pub struct TypeInfo {
    pub name: String, // Matches C/C# style field names for type definitions (default empty)
    #[serde(skip_serializing_if = "Option::is_none")]
    pub description: Option<String>,
}

/// Represents
