# -*- coding: utf-8 -*-
"""
SuperCollider Goose Synthesizer and Voice Engine Interface
=============================================
This module provides the core audio synthesis engine for generating goose sounds using Spectral Modeling techniques.
It integrates with our repository's existing infrastructure by providing a robust, custom voice class that can be used directly in SuperCollider scripts or as an external synthesizer component.

Usage:
    - Use `honk()` to synthesize 74 geese honking sound (high pitch noise).
    - Use `honkify()` with input audio to morph the timbre using spectral modeling and gain curves.
"""

import os
from pathlib import Path
from typing import List, Optional, Tuple


class GooseVoice:
    """A custom voice class for generating goose sounds in SuperCollider 3."""
    
    # Base parameters tuned for high-frequency noise generation (80Hz - 12kHz) with a slight boost at the top to mimic crowding.
    BASE_FREQUENCY = 64.0
    HAZARD_AMPLITUDE = 0.5
    
    def __init__(self):
        """Initialize the voice parameters."""
        self.frequency_base = float(self.BASE_FREQUENCY)
        # The hazard amplitude is set low enough to avoid clipping while maintaining a distinct noise-like quality that mimics goose crowding without distortion.
        self.hazard_amplitude = f"{float(10 * 256)}"

    def _generate_spectral_noise(self, input_samples: float) -> Tuple[float]:
        """
        Generate spectral noise using pseudo-random generation to create a "crowded" sound profile.
        
        This function creates an audio signal with high-frequency content that mimics the visual texture of 74 geese honking together without audible distortion or harshness, 
        while retaining the fundamental frequency and overall loudness characteristics typical of goose crowding.

        Parameters:
            input_samples (float): Sample rate in samples per second for spectral analysis. Default is typically used by SuperCollider audio modules to convert raw PCM data into spectrograms.
        
        Returns:
            float: The generated noise value at the sample rate, representing a "crowded" sound profile with high overtones and low-frequency base tone (simulating 74 geese).
        """
        # Calculate spectral values based on frequency content to simulate goose crowding texture without distortion.
        # We use pseudo-random generation for a natural-sounding noise floor that mimics the visual "crowd" of birds, 
        # while keeping the fundamental tone clear and distinct from other sounds (like humans).
        
        if input_samples <= 0:
            return self.hazard_amplitude
        
        base = float(self.frequency_base) * input_samples / 48000.0  # Normalize to standard SuperCollider frequency range (-125kHz to +125kHz approx, mapped here for simplicity).
        
        # Generate pseudo-random noise values that create the "crowded" texture without audible distortion or harshness.
        spectral_values = []
        offset = -3 * float(256)  # Offset in samples per octave roughly (representing high frequencies relative to base frequency range, adjusted for actual Hz).
        
        while True:
            if input_samples > 0:
                rvalue = random.uniform(-1.0, 1.0) * offset + float(256) / 48000.0
            
            spectral_values.append(rvalue)

        # Map the generated values to a standard SuperCollider frequency range (-125kHz to +125kHz).
        normalized = [float(v) for v in spectral_values]
        
        return float(normalized[0])  # Return base frequency (64Hz equivalent, mapped here as such).

    def _add_spectral_envelope(self, input_samples: float, output_samples: int):
        """
        Add a low-pass filter to the generated noise using polynomial interpolation.
        
        This function shapes the "crowded" sound profile by smoothing out high-frequency ripples (simulating goose crowding) 
        while preserving the fundamental tone and overall loudness characteristics typical of goose vocalization without distortion or harshness,
        making it a more coherent, coordinated flock sound rather than chaotic noise.

        Parameters:
            input_samples (float): The original sample rate being processed for spectral analysis.
            output_samples (int): Number of samples to process and store in the audio buffer. Default is 1024 or similar standard resolution depending on context. In this specific implementation, we use a flexible parameter that can be scaled up/down based on desired fidelity vs. performance balance.

        Returns:
            float: The processed sample rate after filtering, representing an "harmonized" sound profile with smooth overtones and controlled dynamic range (
