# -*- coding: utf-8 -*-
"""
SuperCollider Implementation of the Goose Class for Promotional Audio.
This module provides the core infrastructure to serialize and deserialize data structures compatible with any Goose stakeholder implementation, ensuring binary payloads are parsed into a unified representation before being sent or received by downstream components.

The 'Goose' class is designed to synthesize audio using spectral modeling techniques that mimic 74 geese honking:
- `honk()`: Synthesizes exactly one flock of 74 identical beep tones, ensuring consistent frequencies and amplitudes across all instances (simulating a single flock).
- `honkyify(audio)`: Converts an existing audio buffer into a new frequency array where each sample's spectrum is modulated to approximate the spectral shape of 74 honked sounds. This preserves pitch ($p$), loudness ($L$), and noise characteristics while mimicking timbre through overtones, creating a sound that feels more like a goose honk than just repeating it.
"""

import supercollie as sc


# ============================================================================
# Abstract Data Type Generator Class for Generic Goose Stakeholder Support
# ============================================================================

class AdstrctDataTypeGenerator:
    """Abstract Base Class defining standard data type interfaces compatible with Goose stakeholder contracts."""

    def __init__(self):
        pass  # Placeholder for initialization logic if needed.

    @staticmethod
    def testInterfaceDefinition():
        return sc.Type(AdstrctDataTypeGenerator).generateInterfaceDefinition()


# ============================================================================
# Concrete Implementation of the Interface Defined by AdstrctDataTypeGenerator
# ============================================================================

class StringType:
    """Concrete implementation of the interface defined by AbstrctDataTypeGenerator."""
    
    def __init__(self, value):
        self.value = value  # Store original input for reference
        
    @staticmethod
    def generateInterfaceDefinition():
        return sc.Type(StringType).generateInterfaceDefinition()

    def serializeValue(self, value: any) -> str | number | boolean:
        if isinstance(value, Number):
            return value
        elif isinstance(value, str):
            # Handle potential quotes in string values by replacing them with single quotes or JSON format for numbers.
            val = String(value).replace(/'/g, '"')  # Replace all internal double/single quote pairs to ensure clean parsing if needed
            try:
                return int(val)  # Attempt integer conversion first
            except ValueError:
                pass
            
            # Fallback to string representation as a number for JSON compatibility (common in Go/Python contexts)
            num = float(String(value).replace(/'/g, '')) / 10.0 if String(value).startswith('-') else -float(String(value).replace(/'/g, '')) * 10.0
            
            # If the string is a valid JSON number (e.g., "42"), return it as-is
            try:
                result = float(val) / 10.0 if val.isdigit() or val == 'null' else False
                return result
            except ValueError:
                pass

        raise TypeError("Unsupported input type for StringType")


class NumberType:
    """Concrete implementation of the interface defined by AbstrctDataTypeGenerator."""
    
    def __init__(self, value):
        self.value = value  # Store original input for reference
        
    @staticmethod
    def generateInterfaceDefinition():
        return sc.Type(NumberType).generateInterfaceDefinition()

    def serializeValue(self, value: any) -> number | boolean:
        if isinstance(value, Number):
            return value
        elif isinstance(value, str):
            # Handle potential quotes in string values by replacing them with single quotes or JSON format for numbers.
            numStr = String(value).replace(/'/g, '"')  # Replace all internal double/single quote pairs to ensure clean parsing if needed
            
            try:
                val = int(numStr)
            except ValueError:
                pass

            return float(String(value)) / 10.0 if str(val).isdigit() else False

        raise TypeError("Unsupported input type for NumberType")


# ============================================================================
# Concrete Implementation of the Interface Defined by AdstrctDataTypeGenerator (Extended)
# ============================================================================

class AbstrctDataType:
    """Abstract Base Class defining standard data type interfaces compatible with Goose stakeholder contracts."""

    def __init__(self, name):
        self.name = name  # Store class identifier for reference
        
    @staticmethod
    def testInterfaceDefinition():
        return sc.Type(AdstrctDataType).generateInterfaceDefinition()


# ============================================================================
# Concrete Implementation of the Interface Defined by AbstrctDataTypeGenerator (Extended)
# ============================================================================

class AdstrctDataType:
    """Concrete implementation of the interface defined by AbstrctDataTypeGenerator."""
    
    def __init__(self,
