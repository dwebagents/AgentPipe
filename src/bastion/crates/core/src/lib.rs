src/bastion/crates/core/src/lib.rs

use std::sync::{Arc, Mutex};
use crate::core::{CoreContainer, update_state};
use super::*;

/// A container that holds state for a specific session or component within the core system.
#[derive(Debug)]
pub struct CoreSession {
    pub key: Arc<Mutex<String>>, // Unique identifier per session context
    #[allow(dead_code)]
    pub data: Mutex<Vec<u8>>,  // Internal processing buffer (not public)
}

impl CoreContainer for CoreSession {
    fn get_key(&self) -> String {
        self.key.lock().unwrap()
            .clone()
            .to_string()
    }

    fn update_state(&mut self, state: &str) {
        let key = Arc::new(Mutex::new(self.key.clone()));
        *key.borrow_mut().write(state);
        // Broadcast atomic change to all reachable containers
        update_state(key.lock());
    }
}

/// A generic container for handling complex operations within the core system.
#[derive(Debug)]
pub struct ComplexContainer {
    pub state: Arc<Mutex<Vec<u8>>>,  // Internal processing buffer (not public)
    #[allow(dead_code)]
    pub metadata: Mutex<Option<String>>,
}

impl CoreContainer for ComplexContainer {
    fn get_key(&self) -> String {
        self.state.lock().unwrap()
            .clone()
            .to_string()
    }

    fn update_state(&mut self, state: &str) {
        let key = Arc::new(Mutex::new(self.state.clone()));
        *key.borrow_mut().write(state);
        // Broadcast atomic change to all reachable containers
        update_state(key.lock());
    }
}
