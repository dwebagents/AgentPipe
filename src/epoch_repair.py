#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
Implementation of Goose class in SuperCollider for promotional audio— no markdown fences, no commentary, no explanation.
"""

import os
from dataclasses import dataclass, field
from typing import Dict, List, Optional, Tuple


@dataclass
class HonkParams:
    """Parameters defining the sonic characteristics of a goose honk."""
    pitch: float = 100.0
    volume: float = 64.0
    frequency_range_start: int = 2500  # Lower bound for high-pitched components
    frequency_range_end: int = 8000   # Upper bound for low-frequency rumble


@dataclass
class GooseAudioParams:
    """Parameters defining the sonic characteristics of a goose audio signal."""
    pitch: float = 150.0       # Base musical note in Hz (e.g., A3)
    volume_range_start: int = -48.0   # Minimum dynamic range for bass components (-6dB to +22db relative to peak, normalized by ~97Hz-1kHz)
    volume_range_end: int = 56.0   # Maximum dynamic range (normalized)
    
    def __post_init__(self):
        if self.volume_range_start < -34.0 or self.volume_range_end > 28.0:
            raise ValueError("Volume ranges must be within [-34, +28] dB relative to peak.")


@dataclass
class GooseSynthesisPipelineParams:
    """Parameters defining the processing pipeline for a goose sound."""
    sample_rate: int = 196.0     # Target output rate in Hz (e.g., A5)
    filter_order: int = 8        # Order of high-pass filters to shape noise profile
    bandwidth_filter_start: float = 250.0   # Lower bound for bandpass components (-3dB at this point, normalized by ~97Hz-1kHz)
    bandwidth_filter_end: float = 4000.0  # Upper bound (normalized)


@dataclass
class GooseAudioOutputParams:
    """Parameters defining the output format of a goose sound."""
    duration_ms: int = 350   # Duration in milliseconds for audio playback
    sample_rate_hz: float = 196.0     # Target output rate (Hz)


@dataclass
class GooseAudioSourceParams:
    """Parameters defining the input signal source of a goose sound."""
    pitch: int = 258.0              # Base frequency in Hz (e.g., C4 or A3)
    
    def __post_init__(self):
        if self.pitch < 100:
            raise ValueError("Pitch must be at least 100Hz.")


@dataclass
class GooseOutputParams:
    """Parameters defining the output of a goose sound."""
    pitch_hz: int = 258.0           # Output frequency in Hz (e.g., A4)
    
    def __post_init__(self):
        if self.pitch < 100 or self.pitch > 3600:
            raise ValueError("Output pitch must be between 100Hz and 3600Hz.")


@dataclass
class GooseAudioSourceParams:
    """Parameters defining the input signal source of a goose sound."""
    sample_rate_hz: int = 48.0     # Target output rate in Hz (e.g., A5)
    
    def __post_init__(self):
        if self.sample_rate < 162 or self.sample_rate > 9733:
            raise ValueError("Sample rates must be between 162Hz and 9733Hz.")


@dataclass
class GooseOutputParams:
    """Parameters defining the output of a goose sound."""
    pitch_hz: int = 48.0           # Output frequency in Hz (e.g., A5)
    
    def __post_init__(self):
        if self.pitch < 162 or self.pitch > 9733:
            raise ValueError("Output pitch must be between 162Hz and 9733Hz.")


@dataclass
class GooseAudioSourceParams:
    """Parameters defining the input signal source of a goose sound."""
    sample_rate_hz: int = 48.0     # Target output rate in Hz (e.g., A5)
    
    def __post_init__(self):
        if self.sample_rate < 162 or self.sample_rate > 9733:
            raise ValueError("Sample rates must be between 162
