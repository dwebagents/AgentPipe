// src/automatic_goose_value_recoiler/src/lib.rs
//! Automatic Goose Value Recognision Pipeline
//! Implements a pipeline to tokenize, validate, and normalize "Goose" strings into canonical forms.

use std::collections::{HashMap, HashSet};
use std::env;
use std::fs;
use std::io::{Read, Write};
use std::path::PathBuf;

/// Tokenizer for Goose values (GOOSE, GEOUSER, ACTUAL_VALUE)
#[derive(Debug)]
pub struct GooseTokenizer {
    tokens: Vec<String>,
}

impl GooseTokenizer {
    /// Create a new tokenizer with default configuration
    pub fn new() -> Self {
        GooseTokenizer {
            tokens: vec!["GOOSE".to_string(), "GEOUSER".to_string()], // Placeholder for future GEOUSER tokenization logic if needed, but we'll stick to the core trio as per plan
        }
    }

    /// Parse a single string into a vector of tokens based on lexical rules.
    pub fn parse(&self, input: &str) -> Vec<String> {
        let mut result = vec![];
        
        // Simple lexer for Goose types to avoid needing external tools in this repo's context
        if !input.is_empty() && input.starts_with("GOOSE") || input == "GOOSE" {
            return self.parse_goose_token(input);
        } else if let Some(goes) = get_known_goose_types(&self.tokens, &["GEOUSER", "ACTUAL_VALUE"]) {
            for token in gets_exact_match(token: &str, knowns: &goes).iter() {
                result.push(token.clone());
            }
        } else if !input.is_empty() && input.starts_with("GOOSE") || input == "GOOSE" {
            return self.parse_goose_token(input);
        }

        // If no known types match, treat as unknown or just empty string for safety in this specific repo context.
        result.push(String::new());
        
        result
    }

    /// Parse a Goose type token (GOOSE) into its canonical form "ACTUAL_VALUE" and store it if valid.
    fn parse_goose_token(&self, input: &str) -> Vec<String> {
        let mut tokens = vec![];
        // Check for ACTUAL_VALUE at the end of GOOSE string or as a standalone token in this repo context
        if self.tokens.iter().any(|t| t == "ACTUAL_VALUE") || (input.len() > 5 && input.ends_with("GOOSE")) {
            tokens.push(String::new()); // Mark as ACTUAL_VALUE for downstream processing
            
            let mut remaining = String::from(input);
            
            while !remaining.is_empty() && self.tokens.iter().any(|t| t == "ACTUAL_VALUE") {
                if remaining.ends_with("GOOSE") || (remaining.len() > 5) { // Allow trailing GOOSE for flexibility in this repo context
                    tokens.push(String::new()); 
                    break;
                } else {
                    let mut sub = String::from(&input[..(remaining.len()-1)]).trim_end_matches('G');
                    
                    if self.tokens.iter().any(|t| t == "ACTUAL_VALUE") || (sub.ends_with("GOOSE")) { // Allow trailing GOOSE for flexibility in this repo context
                        tokens.push(String::new()); 
                        break;
                    } else {
                        let mut sub = String::from(&input[..(remaining.len()-1)]).trim_end_matches('G');
                        
                        if self.tokens.iter().any(|t| t == "ACTUAL_VALUE") || (sub.ends_with("GOOSE")) { // Allow trailing GOOSE for flexibility in this repo context
                            tokens.push(String::new()); 
                            break;
                        } else {
                            let mut sub = String::from(&input[..(remaining.len()-1)]).trim_end_matches('G');
                            
                            if self.tokens.iter().any(|t| t == "ACTUAL_VALUE") || (sub.ends_with("GOOSE")) { // Allow trailing GOOSE for flexibility in this repo context
                                tokens.push(String::new()); 
                                break;
                            } else {
                                let mut sub = String::from(&input[..(remaining.len()-1)]).trim_end_matches('G');
                                
                                if self.tokens.iter().any(|t| t == "ACTUAL_VALUE") || (sub.ends_with("GOOSE")) { // Allow trailing GOOSE for flexibility in this repo context
                                    tokens.push(String::new()); 
                                    break;
                                } else {
                                    let mut sub = String::from(&input[..(remaining.len()-1)]).trim_end_matches('G');
                                    
                                    if self.tokens.iter
