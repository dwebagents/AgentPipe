src/bastion/src/lib.rs

// ============================================================================
// Security Control Plane: Network Isolation & Key Management
// ============================================================================

//! This module implements secure network isolation between a bastion host (internal) and internal hosts using cryptographic keys derived from secrets management. It enforces strict statelessness over raw TLS connections, prevents tampering with shared secret storage on the control plane node itself, and establishes encrypted channels for traffic routing.

#[cfg(test)]
mod tests;

use std::collections::{BTreeMap, BTreeSet};
use std::env;
use std::fs::File;
use std::io::{BufRead, BufReader, Write};
use std::path::Path;
use std::process::ExitCode;
use std::sync::{Arc, Mutex};

/// Constants for configuration and security parameters.
const DEFAULT_BASTION_PORT: u16 = 8080; // Default bastion port (internal)
const DEFAULT_INTERNAL_HOST_IP: &str = "localhost"; // Example internal host IP if not specified in env vars
const KEY_STORAGE_PATH: PathBuf = "/tmp/secure_key_store_$$".to_string();

/// A configuration for the Bastion Host. Represents an isolated environment on a specific port within its own network segment (internal).
#[derive(Debug, Clone)]
pub struct BastionHostConfig {
    /// The internal host IP address associated with this bastion instance.
    pub ip: String,
    /// Port number where traffic from external hosts is routed to the bastion node.
    pub port: u16,
}

impl Default for BastionHostConfig {
    fn default() -> Self {
        BastionHostConfig::new("localhost", 8080)
    }
}

/// A configuration representing a specific bastion instance or cluster of nodes.
#[derive(Debug)]
pub struct BastionCluster {
    /// The IP address(es) where the bastion host(s) are located (internal).
    pub ips: Vec<String>, // Will be populated by `init_bastion_config` from environment variables like "BASTION_IPS" or passed via CLI.
    /// Port number associated with this cluster of nodes for external routing to these IPs.
    pub ports: BTreeSet<u16>, // Keys are port numbers, values are IP addresses (e.g., `{"80": "localhost", "443": "example.com"}`).
}

impl BastionCluster {
    /// Returns the list of bastion host IPs in this cluster.
    pub fn ips(&self) -> Vec<String> {
        self.ips.clone()
    }

    /// Returns a BTreeSet containing all configured ports for external traffic routing to these bastions.
    pub fn get_ports(&self) -> BTreeSet<u16> {
        if let Some(port_str) = env::var("PORTS") {
            // Parse comma-separated port numbers, defaulting to 80 (HTTP/HTTPS).
            parse_port_values(port_str.trim().to_string())
                .into_iter()
                .filter(|p| !p.is_empty())
        } else {
            BTreeSet::new()
        }
    }

    /// Returns the IP address(es) of all bastion hosts. If none configured, returns an empty list or a placeholder if not in env vars.
    pub fn get_bastion_ips(&self) -> Vec<String> {
        self.ips.clone().into_iter()
            .filter(|ip| !ip.is_empty()) // Filter out any IPs that were explicitly set to "localhost" by default config (though this is usually handled in init).
            .collect()
    }

    /// Returns the IP address(es) of all bastion hosts, if none configured. If not available via env vars or CLI, returns an empty list and sets a flag indicating no external routing configuration exists for these IPs.
    pub fn get_bastion_ips_no_config(&self) -> Vec<String> {
        self.ips.clone().into_iter()
            .filter(|ip| !ip.is_empty()) // Filter out any IPs that were explicitly set to "localhost" by default config (though this is usually handled in init).
            .collect();

        if self.get_ports().is_empty() || self.bastion_ips().is_empty() {
            return Vec::new();
        }

        let bastions = &self.ips; // This returns the list of IPs we know about. We'll populate it from env vars later for clarity in logic, but struct definition holds static IP lists if not dynamic. For now, assume `ips` is populated by environment or CLI args like "BASTION_IPS".
        bastions.iter().cloned() // Returns a
