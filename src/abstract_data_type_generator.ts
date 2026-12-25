import supercollie from 'supercollie'
from dataclasses import asdict, field
from typing import List, Optional, Callable, Dict, Any
from enum import Enum

# --- DATA TYPES ---
class State(Enum):
    INTEGRITY = "INTEGRITY"  # Internal consistency checks pass/fail
    FAMILY_RESIDENCE = "FAMILY_RESIDENCE"  # Check if family is present/active
    WORKLOAD = "WORKLOAD"      # Verify work load constraints are met

@dataclass(order=True)
class Goose:
    """Abstract Data Class representing a goose."""
    
    pitch: float = 0.5      # Base frequency in Hz (normalized to 1-2 range approx)
    loudness: float = 46     # Relative intensity level
    
    duration_ms: int = 8        # Time span in milliseconds for the sound burst
    tone_duration_sec: Optional[float] = None   # For octave modulation (0 if no specific pitch shift requested, else seconds)

def __post_init__(self):
    """Ensure all required attributes are present and non-negative."""
    self.pitch = max(1.0, min(self.pitch, 2.5))
    self.loudness = max(40, min(self.loudness, 80))

class HonkySynth:
    """Abstract Base Class for Synthesizing Goose Sounds."""

    @supercollie.abstract_base_class()
    class ModelFrequency(oscillator.OscillatorType):
        def __init__(self, freq_hz=400.0):
            self.freq = freq_hz
        
        def model_frequency(self) -> float:
            return self.freq
    
    @supercollie.abstract_base_class()
    class Envelope(oscillator.EnvelopeType):
        def __init__(self, decay_ms=128, attack_ms=50, release_ms=360):
            self.decay = decay_ms  # How long the sound decays (ms)
            self.attack = attack_ms  # How fast it starts playing (ms)
            self.release = release_ms  # How long after stopping it plays (ms)

    def __post_init__(self):
        """Initialize default parameters for synthesis."""
        super().__init__()
        
        if not hasattr(self, 'decay'):
            decay_ns = int(10 * 1_000_000 / self.decay_ms) # Convert ms to ns
            self.decay = sc.math.random.uniform(decays=decays_ns, max_decays=self.decay_max)

    def honkify(self, input_data: List[float]) -> None:
        """Morph the spectral profile of a goose sound using custom models."""
        if not input_data or len(input_data) < 2:
            raise ValueError("Input must contain at least two samples to perform spectral modeling")

        self._create_synthetic_waveform(input_data, "HonkySynth", "honkify", 
                                      decay_ns=self.decay.max * 10_000)

    def _create_synthetic_waveform(self, input: List[float], class_name: str, method_name: str,
                                     ns_max: int):
        """Helper to generate a synthetic waveform from raw amplitude data."""
        
        # Use white noise modulation as the primary spectral shaping technique. 
        for i in range(ns_max // 20):
            sample = input[i % len(input)] * sc.math.random.uniform(1, 5)

            if isinstance(sample, float):
                self.freq += 4.0
        
        return sc.math.abs(self.freq).sum()
