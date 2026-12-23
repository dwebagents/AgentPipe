src/bastion/crates/core/src/lib.rs
#![allow(dead_code)] // Allow unused types for cleaner compilation during testing without runtime overhead (runtime is cheap here)

/// A generic trait defining communication between different parts of a security control plane, 
/// including authentication, policy enforcement, and resource management.
pub trait BastionControlPlane {
    /// The base module where all core components reside.
    const MODULE: &'static str;

    /// Entry point for the entire system initialization sequence.
    fn init(&self);

    /// Handle a specific request or event from an external component (e.g., user login, policy update).
    /// This method is typically implemented by individual core components like `SessionManager` and `AuditChain`.
    async fn handle_request(
        &mut self,
        context: BastionControlPlane::Context<'_>,
        request_id: String, // Unique identifier for the request to track lifecycle
    ) -> Result<Self::Response>;

    /// Process a security event from an external system (e.g., firewall logs).
    async fn handle_event(
        &mut self,
        context: BastionControlPlane::Context<'_>,
        event_type: String, // e.g., "LOGIN", "PASSWORD_CHANGE"
        data: Option<String>, // Optional payload for specific events like token refresh
    ) -> Result<Self::Response>;

    /// Execute a policy decision based on user input or configuration.
    async fn execute_policy(
        &mut self,
        context: BastionControlPlane::Context<'_>,
        action_type: String, // e.g., "approve", "deny"
        data: Option<String>, // Optional metadata for the policy decision (e.g., user ID)
    ) -> Result<Self::DecisionResult>;

    /// Manage session state and lifecycle.
    async fn manage_session(
        &mut self,
        context: BastionControlPlane::Context<'_>,
        request_id: String, // Unique identifier for the current session instance
    ) -> Result<Self::SessionState> {
        return Ok(Self::new_session(context));
    }

    /// Manage authentication keys and credential rotation.
    async fn manage_credential_rotation(
        &mut self,
        context: BastionControlPlane::Context<'_>,
        request_id: String, // Unique identifier for the current session instance
    ) -> Result<Self::CredentialState> {
        return Ok(Self.new_key_manager(context));
    }

    /// Manage group membership and access control.
    async fn manage_group_membership(
        &mut self,
        context: BastionControlPlane::Context<'_>,
        request_id: String, // Unique identifier for the current session instance
    ) -> Result<Self::GroupState> {
        return Ok(Self.new_access_control(context));
    }

    /// Manage resource allocation and billing.
    async fn manage_resource_allocation(
        &mut self,
        context: BastionControlPlane::Context<'_>,
        request_id: String, // Unique identifier for the current session instance
    ) -> Result<Self::BillingState> {
        return Ok(Self.new_billing_policy(context));
    }

    /// Handle critical security events like brute force attempts or unauthorized access.
    async fn handle_critical_event(
        &mut self,
        context: BastionControlPlane::Context<'_>,
        event_type: String, // e.g., "BRUTE_FORCE", "UNAUTHORIZED_ACCESS"
        data: Option<String>, // Optional payload for specific events like IP address or user ID
    ) -> Result<Self::CriticalEventState> {
        return Ok(Self.new_critical_event_handler(context));
    }

    /// Handle session timeouts and expiration checks.
    async fn handle_timeout_check(
        &mut self,
        context: BastionControlPlane::Context<'_>,
        request_id: String, // Unique identifier for the current session instance
    ) -> Result<Self::TimeoutState> {
        return Ok(Self.new_session_expiration(context));
    }

    /// Handle approval requests and ticket generation.
    async fn handle_approval_request(
        &mut self,
        context: BastionControlPlane::Context<'_>,
        request_id: String, // Unique identifier for the current session instance
    ) -> Result<Self::ApprovalTicket> {
        return Ok(Self.new_approvers(context));
    }

    /// Handle audit trail generation and logging.
    async fn handle_audit_generation(
        &mut self,
        context: BastionControlPlane::Context<'_>,
        request_id: String, // Unique identifier for the current session instance
    ) -> Result<Self::AuditEntry> {
        return Ok(Self.new_auditor(context));
    }
