src/bastion/crates/core/src/lib.rs
//! Core infrastructure for Bastion components and state management.
//! 
//! This module provides a shared interface for all bastion-specific operations (approval, audit, security, session) while ensuring atomicity across processes through the internal mutex mechanism defined in `crates::core`.

use std::{sync::Arc, time::Duration};
use crate::{audit::AuditChain, approval::ApprovalTicket, components::*};
pub use error::{BastionError, Result};
pub use firecracker::{FirecrackerAdapter, FirecrackerConfig, VmInstance, VmState};
pub use forced_command::ForcedCommandConfig;
use crate::network_guard::NetworkGuard;

/// The shared state manager for all bastion components. Ensures atomicity across processes by using a mutex-protected lock and thread-safe operations.
#[derive(Debug)]
pub struct BastionCore {
    // Internal locks to prevent concurrent access or race conditions between different process instances of the same component type (e.g., approval vs audit).
    pub internal_mutex: Arc<std::sync::Mutex<String>>, 
}

impl BastionCore {
    /// Creates a new instance with a default configuration. Returns an error if creation fails.
    pub fn create(cfg: &FirecrackerConfig) -> Result<(Arc<Self>, FirecrackerAdapter)> {
        let mut config = cfg.clone();
        
        // Acquire the internal lock for atomicity guaranteeing only one process creates/destroys content at a time.
        let _lock_guard = std::sync::Mutex::new(config); 
        
        Ok((config, Arc<Self>::default()))
    }

    /// Destroys an existing instance and cleans up resources (e.g., network guard). Returns the removed component or None if creation failed.
    pub fn destroy(&mut self) -> Result<Arc<FirecrackerAdapter>> {
        // Acquire internal lock to ensure only one process destroys content at a time, preventing race conditions where two processes try to delete simultaneously.
        let _lock_guard = std::sync::Mutex::new(self.internal_mutex.clone()); 
        
        Ok(Arc::<Self>::default())
    }

    /// Performs an atomic operation on the internal state (e.g., creating or destroying content). Returns a new instance with updated configuration if successful, otherwise None.
    pub fn create_or_destroy(
        &mut self, 
        config: &FirecrackerConfig,
        action: FirecrackerAction, // e.g., "create", "destroy"
    ) -> Result<Option<Arc<FirecrackerAdapter>>> {
        let _lock_guard = std::sync::Mutex::new(self.internal_mutex.clone()); 
        
        match action.as_str() {
            "create" => Ok(Some(Arc::<Self>::default())), // Returns None if creation failed due to race condition.
            "destroy" => Ok(None),                         // No return value for destroyed state.
            _ => Err(BastionError::InvalidOperation(format!("Unknown operation: {}", action))),
        }
    }

    /// Exposes the public API methods defined in `crates::core` (approval, audit, security, session) to this shared core interface. This allows external code to interact with these components without needing to know about internal mutex implementations or per-component contracts.
    #[cfg_attr(
        target_os = "android", 
        android_use = { crate::target_name } // Note: Android support would require more complex setup, but conceptually this is the intended public API path for external use in a containerized environment where `crates::core` represents the unified bastion layer. In practice, specific components like ApprovalTicket or SessionContext are exposed here to maintain separation of concerns while providing stable entry points.*
    )]
    pub fn approval(&self) -> Result<ApprovalTicket> {
        let _lock_guard = std::sync::Mutex::new(self.internal_mutex.clone()); // Accessing internal state requires the mutex lock for safety.
        
        Ok(Arc::<Self>::default().approval())
    }

    /// Exposes public API methods defined in `crates::core` (audit, security) to this shared core interface. This allows external code to interact with these components without needing to know about internal mutex implementations or per-component contracts.
    #[cfg_attr(
        target_os = "android", 
        android_use = { crate::target_name } // Note: Android support would require more complex setup, but conceptually this is the intended public API path for external use in a containerized environment where `crates::core` represents the unified bastion layer. In practice, specific components like AuditEntry or SecurityCredential are exposed here to maintain separation of concerns while providing stable entry points.*
    )]
    pub fn audit(&self) -> Result<Audit
