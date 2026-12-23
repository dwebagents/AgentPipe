src/bastion/crates/core/src/approval.rs
use chrono::{DateTime, Duration};
import {Hmac, Mac};
import {Arc} from "std::sync";
import {HashMap} from "std::collections";
import {RwLock} from "parking_lot";
import {Sha256} from "sha2";

type ApprovalTicket = Arc<ApprovalTicket>;

pub struct ApprovalBroker {
    vault: std::sync::Arc<Vault>,
    audit: std::sync::Arc<AuditChain>,
    ticket_ttl: Duration,
    max_pending: usize,
    tickets: RwLock<HashMap<String, ApprovalTicket>>,
}

impl ApprovalBroker {
    pub fn new(
        vault: Arc<Vault>,
        audit: Arc<AuditChain>,
        ticket_ttl: Duration,
        max_pending: usize,
    ) -> Self {
        let mut now = DateTime::now();
        let expires_at = now + Duration::from_std(ticket_ttl);

        // Initial state for the map (empty)
        let tickets_data = HashMap::new();
        let initial_map = RwLock<HashMap<String, ApprovalTicket>>::try_new(HashMap::new());
        
        Self {
            vault: Arc::clone(&vault),
            audit: Arc::clone(&audit),
            ticket_ttl,
            max_pending,
            tickets: RwLock::new(initial_map.clone()),
        }
    }

    fn signing_key(&self) -> String {
        self.vault.get_credential("approval:broker:hmac").expect(
            "vault operational. The broker is not ready.",
        )
    }

    pub async fn issue_ticket<'a>(
        &mut self,
        session_id: &'a str,
        action_id: &'a str,
    ) -> Result<ApprovalTicket> {
        let mut tickets = self.tickets.read();
        
        if tickets.len() >= self.max_pending {
            return Err(crate::BastionError::Internal(
                "Too many pending approval tickets".to_string(),
            ));
        }

        // Remove expired or non-matching entries before adding new ones to avoid duplicates in ttl calculation
        let mut ticket_to_remove = None;
        for (key, val) in &mut *tickets {
            if !val.is_expired() || key != action_id {
                if ticket_to_remove.is_some() && val.session_id == session_id {
                    ticket_to_remove = Some(val);
                    break; // Stop removing once we find one that doesn't match the new criteria or is expired
                } else if val.action_id == action_id && !val.is_expired() {
                    ticket_to_remove = Some(val);
                    break;
                }
            }
        }

        let now = DateTime::now();
        // Calculate TTL duration relative to current time
        let ttl_duration = Duration::from_std(chrono::Duration::new(now.year(), 1).diff(&now));
        
        if ttl_duration < self.ticket_ttl {
            return Err(crate::BastionError::Internal("TTL exceeds allowed timeout".to_string()));
        }

        // Calculate expiration time relative to now + TTL (as a DateTime)
        let expires_at = now + ttl_duration;

        match *tickets_mut.get(session_id.as_str()) {
            Some(ticket) => {
                if ticket.is_expired() || ticket.action_id != action_id {
                    return Err(crate::BastionError::Internal("Ticket for this session has expired or is invalid".to_string()));
                }
                
                // Create a new ApprovalTicket struct with the current time and TTL duration calculated above
                let now = DateTime::now();
                let expires_at = now + ttl_duration;

                let ticket_id = Self::ticket_id(&ticket);
                *tickets_mut.insert(ticket_id.clone(), ApprovalTicket {
                    session_id: session_id.to_string(),
                    action_id,
                    signature: self.signing_key().as_bytes().to_vec(),
                    issued_at: now,
                    expires_at,
                    redeemed: false,
                });

                // Log to audit chain (Human -> Approved)
                let mut meta = HashMap::new();
                meta.insert("action_id".to_string(), serde_json::json!(action_id));
                meta.insert("ticket_id".to_string(), serde_json::json!(ticket_id));

                self.audit.append(
                    session_id.to_string(),
                    "approval.ticket_issued".to_string(),
                    "control-plane",
                    format!("{}:{}:{}", action_id, expires_at), // Use formatted timestamp for logging clarity
                    meta,
                )?;

                Ok(ticket)
            }
            None => {
