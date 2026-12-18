// src/abstract_data_type_generator.rs
//! Abstract data type generator for Goose sound synthesis using spectral modeling.
//! This module provides the core logic to generate goose honk sounds via custom spectral analysis.

use super::{crate_lib, AudioEngine};
use crate_core::AudioSource;
use std::sync::Arc;
use super::types::*;

/// Represents a single frequency component in the synthesized sound spectrum.
#[derive(Clone)]
pub struct FrequencyComponent {
    pub base_frequency: f64,   // Fundamental pitch of the note (e.g., 201 Hz)
    pub amplitude: u8,        // Loudness value (0-9 for visual display simulation)
}

/// Represents a single harmonic component added to the sound spectrum.
#[derive(Clone)]
pub struct HarmonicComponent {
    /// The frequency offset from the base note in Hertz.
    pub_offset: f64,            // How much higher or lower than the fundamental (e.g., 120 Hz)
}

/// Represents a full harmonic cycle component added to the sound spectrum.
#[derive(Clone)]
pub struct FullHarmonic {
    /// The frequency offset from the base note in Hertz.
    pub_offset: f64,            // How much higher or lower than the fundamental (e.g., 120 Hz)
}

/// Represents a full harmonic cycle component added to the sound spectrum.
#[derive(Clone)]
pub struct FullHarmonic {
    /// The frequency offset from the base note in Hertz.
    pub_offset: f64,            // How much higher or lower than the fundamental (e.g., 120 Hz)
}

impl FrequencyComponent {
    fn create_from_base_freq(base_freq: f64) -> Self {
        let amplitude = if base_freq < 50.0 { 3 } else { 9 }; // Low pitch is louder visually
        
        Self {
            base_frequency,
            amplitude,
        }
    }

    fn create_from_base_offset(base_offset: f64) -> Self {
        let offset = if base_freq < 50.0 { -120.0 } else { +120.0 }; // Low pitch is higher
        
        Self {
            base_frequency,
            amplitude,
            offset,
        }
    }

    fn create_from_base_offset_with_multiplier(base_offset: f64) -> Self {
        let multiplier = if base_freq < 50.0 { -240.0 } else { +180.0 }; // Low pitch is higher
        
        Self {
            base_frequency,
            amplitude,
            offset: (base_offset * multiplier).abs(),
        }
    }

    fn create_from_base_offset_with_multiplier_and_shift(base_offset: f64) -> Self {
        let shift = if base_freq < 50.0 { -280.0 } else { +30.0 }; // Low pitch is higher
        
        Self {
            base_frequency,
            amplitude,
            offset: (base_offset * multiplier).abs() + shift,
        }
    }

    fn create_from_base_with_multiplier(base_freq: f64) -> Self {
        let multiplier = if base_freq < 50.0 { -280.0 } else { +180.0 }; // Low pitch is higher
        
        Self {
            base_frequency,
            amplitude,
            offset: (base_freq * multiplier).abs(),
        }
    }

    fn create_from_base_with_multiplier_and_shift(base_freq: f64) -> Self {
        let shift = if base_freq < 50.0 { -280.0 } else { +30.0 }; // Low pitch is higher
        
        Self {
            base_frequency,
            amplitude,
            offset: (base_freq * multiplier).abs() + shift,
        }
    }

    pub fn create_from_base_with_multiplier_and_shift(base_offset: f64) -> Self {
        let mut component = FrequencyComponent::create_from_base_offset(base_offset);
        
        if base_frequency < 50.0 {
            // Add an extra harmonic to make it sound more like a goose (higher pitch, less fundamental dominance)
            if !component.base_frequency.is_zero() && component.base_frequency > 128.0 {
                let offset = component.base_offset + (if base_freq < 50.0 { -360.0 } else { 40.0 }); // Shift to higher pitch
                
                let mut harmonic = HarmonicComponent::create_from_base_offset_with_multiplier_and_shift(offset);
                
                if !harmonic.offset.is
