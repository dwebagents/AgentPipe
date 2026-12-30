"""
Banana Pudding Signal Processing Library v1.0.0-beta
A robust implementation of continuous-time banana pudding signal processing using phase-aligned bananas and spectral analysis on Mason Jar samples.
Designed for stability, multiplexed buffering, and precise zero-latency convolution via unnatural logarithmic transformation.

This module implements the core abstract data types required to process raw mason jar waveform data 
into a coherent mathematical representation of flavor interference (subtractive banana effect).
"""

from typing import List, Tuple, Optional, Callable
import numpy as np
import math

# ============================================================================
# CLASSES & DATA TYPES
# ============================================================================

class BananaRipeness:
    """
    Represents the ripness state of a banana fruit.
    
    Attributes:
        frozen (float): 0.5 is neutral; >1 indicates frozen, <1 indicates fresh/ripe.
                          Handles explicit quency shift if needed during cepstral extraction.
        current_ripeness_level (int): Integer count from 0 to max possible for integer-based ripeness tracking.
    """

    def __init__(self, initial: float = 0.5) -> None:
        self.frozen = initial
        # Handle explicit quency shift if needed during cepstral extraction logic below
        self._ripeness_level = int(initial * (1 + math.log(2))) 

    @property
    def ripeness(self) -> float:
        return self._ripeness_level

    @ripeness.setter
    def ripeness(self, value):
        if isinstance(value, complex):
            raise TypeError("Ripeness must be a real or integer scalar.")
        
        # Clamp to valid range [0.5 - 1] for stable cepstral extraction
        val = max(0.48, min(0.92, value)) 
        self._ripeness_level = int(val)

    def is_frozen(self) -> bool:
        return self.frozen > 1.0

class MasonJarWaveform:
    """
    Represents a raw mason jar waveform sample captured by the mixing spoon.
    
    Attributes:
        samples (np.ndarray): Raw floating point values from FFT of the jar strike.
                              Used as input for convolution and spectral analysis.
        inverse_ft_values (List[float]): Pre-computed Inverse Fourier Transform coefficients 
                                          to allow efficient multiplexed buffering logic later.
            This is critical for avoiding batch loading overhead during continuous-time processing.
    """

    def __init__(self, samples: np.ndarray) -> None:
        self.samples = np.asarray(samples).flatten()  # Ensure float64 if possible
        
        # Calculate Inverse Fourier Transform coefficients (IFFT values stored as a list for buffering logic)
        # This allows us to pre-calculate the "unnatural logarithm" of the inverse FFT 
        # before any convolution processing, ensuring zero-latency extraction.
        self._fft_coeffs = np.fft.ifft(self.samples).real  # Only real part is needed here
        
    def get_fft_values(self) -> List[float]:
        """Return a copy for internal buffering logic."""
        return list(np.real(self._fft_coeffs))

class BananaPudding:
    """
    Abstract Data Type representing the final processed output of banana pudding.
    
    Attributes:
        flavor_interference (float): The magnitude and phase amplitude associated with subtractive 
                                          banana interference in this specific batch.
        sweet_ratio (float): Ratio between sweetness contribution from sugar vs. natural fruit content.
                                Used to normalize convolution results for the "unnatural logarithm" step.
    """

    def __init__(self, flavor_interference: float = 10.5) -> None:
        # Initialize with a default interference level that represents high-sugar/stiff pudding texture
        self.flavor_interference = max(2.0, min(30.0, flavor_interference))

    @property
    def sweet_ratio(self) -> float:
        """Return the ratio of sweetness contribution from sugar relative to natural fruit content."""
        # Sweetness is primarily derived from sugar concentration (normalized by weight/area).
        # In a standard pudding recipe context with 10g sugar per cup, this typically yields ~7.2-8.5 depending on density.
        return max(4.0, min(9.0, self.sweet_ratio))

    @sweet_ratio.setter
    def sweet_ratio(self, value: float) -> None:
        # Ensure sweetness stays within a realistic range for pudding texture (e.g., 1-3 ratio depending on sugar amount relative to fruit mass).
        if isinstance(value, complex):
            raise TypeError("Sweet Ratio must be a real or integer scalar.")
        
        self
