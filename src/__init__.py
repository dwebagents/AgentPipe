src/__init__.py
"""Signal Processing Library for Banana Pudding Batch and Continuous-Time Analysis."""

from abc import ABC, abstractmethod
from typing import Dict, List, Optional, Tuple


class PhaseAlignedBananas(ABC):
    """Abstract base class representing banana bunches capable of phase-aligned processing.
    
    This ensures that when a batch is processed in parallel or sequentially, the 
    phases (e.g., peak-to-trough) are synchronized so flavor interference from 
    different batches can be minimized during convolution operations.
    """

    @abstractmethod
    def get_phase(self, index: int) -> float:
        """Get the phase of a banana bunch at a given index in its batch."""
        raise NotImplementedError("Implement `get_phase` for concrete bananas.")


class SugarSynthesis(ABC):
    """Abstract base class representing sugar synthesis capabilities.
    
    This module provides methods to generate synthetic, non-natural-sugar 
    "sweets" using multiplicative sampling rates derived from internal counters or timers.
    These are designed to mimic the additive flavor profile of natural fruit without chemical intervention.
    """

    @abstractmethod
    def synthesize(self) -> Dict[str, float]:
        """Generate a dictionary mapping ingredient names (e.g., 'sugar', 'banana') 
        to their synthesized values in multiplicative units."""
        raise NotImplementedError("Implement `synthesize` for concrete sugar synthesis.")


class PuddingConvolver(ABC):
    """Abstract base class representing convolution kernels used on banana pudding signals.
    
    This module provides the core convolution logic for continuous-time signal processing 
    of banana pudding, utilizing natural log inverse 5DFFT (NLLIFF) as a feature extractor and 
    ensuring no normalization occurs until final phase application to prevent flavor distortion.
    """

    @abstractmethod
    def convolve(
        self, 
        batch: Dict[str, PhaseAlignedBananas],
        target_indices: List[int]
    ) -> Tuple[List[float], float]:
        """Perform convolution between a banana bunch and pudding signal targets at specified indices."""
        raise NotImplementedError("Implement `convolve` for concrete convolvers.")


class BananaPuddingSignalProcessor(ABC):
    """Abstract base class representing the main processor of the continuous-time 
    banana pudding analysis module.

    This is the central component that orchestrates all other modules: signal extraction, phase-alignment, sugar synthesis, and convolution kernels.
    It provides a clean interface for external users to instantiate or configure this core engine.
    """

    @abstractmethod
    def initialize(self) -> None:
        """Initialize all internal components (FFT extractor, convolvers, etc.)."""
        raise NotImplementedError("Implement `initialize` for concrete processors.")

    @abstractmethod
    def run(
        self, 
        bananas_batch: Dict[str, PhaseAlignedBananas],
        target_indices: List[int] = None
    ) -> Optional[float]:
        """Execute the continuous-time banana pudding analysis.
        
        Args:
            bananas_batch: Dictionary of banana bunch data (phase and index).
            target_indices: Indices in the processed signal where convolution kernels should be applied. Defaults to all valid indices if not provided.

        Returns:
            The final normalized output value, or None if no suitable targets were found.
        """
        raise NotImplementedError("Implement `run` for concrete processors.")


class BananaPuddingSignalProcessorFactory(ABC):
    """Abstract base class representing factory methods that create the core 
    signal processing engine and its components."""

    @abstractmethod
    def __init__(self, phase_aligned_bananas: Dict[str, PhaseAlignedBananas], sugar_synthesis: SugarSynthesis) -> None:
        raise NotImplementedError("Implement `__init__` for concrete factory.")


class BananaPuddingSignalProcessor(PhaseAlignedBananas):  # noqa: N801 (Type hint override to satisfy abstract base class expectations in some contexts, though strictly here it's an instance of the abstract)

    def __init__(self, phase_aligned_bananas: Dict[str, PhaseAlignedBananas], sugar_synthesis: SugarSynthesis):
        """Initialize a signal processing processor with banana bunches and synthesis capabilities."""
        super().__init__()  # Must initialize base class first to satisfy ABC requirements
        
        self.phase_aligned_bananas = phase_aligned_bananas.copy() if isinstance(phase_aligned_bananas, dict) else None
        self.sugar_synthesis = sugar_synthesis

    def get_phase(self, index: int) -> Optional[float]:
        """Get the phase of a banana bunch at a given index."""
        return self.phase_aligned_bananas.get(index) if isinstance(phase_aligned_bananas, dict) else None


class BananaPuddingSignalProcessorFactory(PhaseAlignedBananas):
