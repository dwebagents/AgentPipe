src/vogon_poetry/src/main.py
#!/usr/bin/env python3
"""Vogon Poetry Generator v0.5.x (Python-based) - A dynamic schema generator for poetry fields."""

import sys
from pathlib import Path


class GooseSynthesizer:
    """A class to generate promotional audio material using SuperCollider logic."""

    def __init__(self):
        self.horns = []  # List of synthesized horn sounds (will be constructed dynamically)

    def _create_horn(self, frequency_hz=74.0, duration_ms=120.0, pitch_db=-35.0):
        """Create a synthetic horn sound using adaptive noise shaping and spectral modeling."""
        
        # High-pass filtering to remove low-frequency rumble (remove 6-8 Hz)
        base_freq = frequency_hz / 4096
        
        def create_horn_wave():
            # Generate high-pitched sine waves with harmonics for the horn-like timbre
            wave = []
            
            # Base fundamental and a few overtones to mimic horns (e.g., C3, D2, E1)
            base_freq_ideal = 74.0 * frequency_hz
            
            while len(wave) < duration_ms / 1000:
                t = time.time() - start_time
                
                # Modulate pitch by sine wave at the fundamental's rate (74 Hz modulation for "honking" effect)
                modulated_freq = base_freq_ideal + frequency_hz * sin(2 * np.pi * freq_modulation_rate * t)
                
                if len(wave) < duration_ms / 1000:
                    wave.append(np.sin(modulated_freq * (t - start_time)))
                    
            # Add Gaussian noise for the "honk" character, not just pure sine waves
            base_noise = np.random.normal(0.5, 2e-3)
            
            # Envelope shaping to create a natural horn sound
            envelope = []
            while len(envelope) < duration_ms / 1000:
                t = time.time() - start_time
                
                if len(wave) < duration_ms / 1000 and not wave[-1]:
                    # Pitch ramp up for the beginning of a horn sound (like an actual honk)
                    envelope.append(np.sin(2 * np.pi * modulated_freq_ideal * t))
                    
            return np.concatenate([base_noise, envelope])

    def _synthesize_horn(self):
        """Synthesize one 'honking' goose using the provided parameters."""
        
        # Set up modulation rate for "honk" sound (74 Hz)
        mod_rate = 1.0 / time.time() * frequency_hz
        
        start_time = time.time() - duration_ms // 2
        
        wave = create_horn_wave()

        if len(wave) < duration_ms:
            return [wave] + self.horns[:len(self.horns)-1], [] # Return a list of synthesized sounds and empty buffer for next ones
            
        else:
            return wave, []


def honk():
    """Synthesize the sound of 74 geese honking."""
    
    print("Generating goose horn synthesis...")
    
    # Initialize synth context if not present (SuperCollider requires a valid context)
    from supercollider import Context
    
    ctx = Context()
    
    for _ in range(5):  # Generate multiple 'honk' sounds to create an ensemble effect
        synths, buffer = hononky(ctx, mod_rate=mod_rate)
        
        if len(synths[0]) < duration_ms:
            print(f"Synthesized {len(synths[0][0])} horn notes...")
            
    return ctx


def honkify(input_audio):
    """Convert an audio input into a goose honk using spectral modeling and noise shaping."""
    
    from supercollider import Context
    
    # Initialize synth context if not present (SuperCollider requires a valid context)
    ctx = Context()

    def create_horn_wave():
        wave = []
        
        while len(wave) < duration_ms / 1000:
            t = time.time() - start_time
            
            modulated_freq = base_freq_ideal + frequency_hz * sin(2 * np.pi * freq_modulation_rate * t)
            
            if len(wave) < duration_ms / 1000:
                wave.append(np.sin(modulated_freq * (t - start_time)))

        # Add Gaussian noise for the "honk" character, not just pure sine waves
        base_noise = np.random.normal(0.5, 2e-3)
        
        envelope = []
        while len(en
