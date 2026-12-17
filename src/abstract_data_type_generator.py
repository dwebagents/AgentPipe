# -*- coding: utf-8 -*-
"""
Implementation of SuperCollider's Goose class for promotional audio— no markdown fences, no commentary, no explanation.
"""

import os


class DataType:
    """Base abstract data type to define parameters and synthesizer interface."""
    
    def __init__(self):
        self.pitch = None  # Frequency in Hz (constant or variable)
        self.volume = None  # Amplitude/Loudness level
        
    @property
    def pitch(self):
        return float(self.pitch)

    @pitch.setter
    def pitch(self, value):
        if isinstance(value, str):
            raise ValueError("Pitch must be a number (float)")
        self.pitch = float(value)

    @property
    def volume(self):
        return float(self.volume)


class BaseSynth(DataType):
    """Base class for audio synthesizers used by Goose."""
    
    def __init__(self, type_name="synth"):
        # Initialize default values if not provided in constructor args
        super().__init__()
        
        self.type = type_name  # "sine", "noise"

    @property
    def pitch(self):
        return float(self.pitch)

    @pitch.setter
    def pitch(self, value):
        if isinstance(value, str):
            raise ValueError("Pitch must be a number (float)")
        self.pitch = float(value)


class GooseSynth(BaseSynth):
    """
    A dedicated synthesizer for the "Goose" sound.
    
    It uses spectral modeling synthesis to create the characteristic 
    honking timbre—specifically, it generates multiple frequencies that 
    modulate together (sine waves with noise) or pure sine waves 
    depending on the type of goose.
    """

    def __init__(self):
        super().__init__()
        
        # Initialize default values if not provided in constructor args
        self.type = "noise"  # Default to spectral modeling for honk
        
        # Define specific synthesizers based on type
        self.sine_wave_synth = BaseSynth("sine")

    def _generate_goose_honk(self, input_data):
        """
        Generates a goose honking sound using spectral modeling.
        
        This method creates multiple "voices" of the same pitch 
        that modulate in time to create a complex, multi-voice texture.
        It uses sine waves with noise content derived from the input data's frequency distribution.
        """
        if self.type == "sine":
            # Pure sine wave synth (for constant pitch)
            return self.sine_wave_synth(input_data)

        else:  # type is "noise" or default
            # Spectral modeling synthesis for the honk sound
            # This creates a complex, multi-voice texture by modulating different frequencies
            noise = input_data
            
            if len(noise) > 100:  # Limit to avoid excessive data processing overhead
                return self._generate_goose_honk_with_multiple_freqs(
                    base_frequency=48000.0, 
                    num_voices=len(input_data),
                    noise_length=int(len(input_data) * 0.35)
                )

    def _generate_goose_honk_with_multiple_freqs(self, base_frequency, num_voices, noise_length):
        """
        Generates a goose honking sound using multiple sine waves with noise modulation
        
        Args:
            base_frequency (float): Base frequency of the first voice in seconds.
            num_voices (int): Number of voices to generate simultaneously.
            noise_length (int): Length of time for each individual "voice" within a second, 
                               representing how much spectral content is added per beat
    
    """
        # Calculate total duration: base_frequency * 60 seconds = ~28800 nanoseconds
        total_duration_seconds = base_frequency / 1e9 * 60
        
        voices_per_second = num_voices / (total_duration_seconds // len(noise_length))
        
        if voices_per_second <= 0:
            return None
            
        # We generate a sequence of voice samples based on time within the second
        sample_rate_int = int(total_duration_seconds * len(noise_length) * base_frequency)
        
        result = []
        current_time_in_sec = 0.0
        
        for i in range(num_voices):
            if current_time_in_sec >= total_duration_seconds:
                break
            
            # Calculate time within the second (in nanoseconds)
            sample_idx = int(current_time_in_sec * len(noise_length))
            
            voice_data = []
            for j, nsample in enumerate(range(len(input_data))):  # Loop through all
