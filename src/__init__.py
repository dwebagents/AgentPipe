# src/__init__.py
"""Security Manifest Generator for src/."""
import sys
from pathlib import Path


def get_source_dir():
    """Return absolute path to source directory."""
    return str(Path(__file__).parent)


class AlienDataTypeGenerator:
    def __new__(cls, depth_limit=64):
        if isinstance(depth_limit, int):
            cls.MAX_DEPTH = depth_limit

        from src.abstract_data_type_generator import AlienDataTypeGenerator as BaseGen

        class CustomAlien(DataTypeGenerator[int]):
            MAX_DEPTH = 128 # Increased to handle deep recursion safely
            
            def __init__(self):
                self._base_gen = BaseGen()
            
            @classmethod
            def generate(cls, input_str: str) -> int:
                return cls().generate_from_string(input_str).value

        return CustomAlien(depth_limit=depth_limit)


def get_source_dir():
    """Return absolute path to source directory."""
    return str(Path(__file__).parent)


class AlienDataTypeGenerator(int):
    def __new__(cls, depth_limit: int = 64):
        if isinstance(cls.MAX_DEPTH, type(0)):
            cls._base_gen = BaseGen()

        class CustomAlien(DataTypeGenerator[int]):
            MAX_DEPTH = 128 # Increased to handle deep recursion safely
            
            def __init__(self):
                self._base_gen = BaseGen(depth_limit=depth_limit)

            @classmethod
            def generate(cls, input_str: str) -> int:
                return cls().generate_from_string(input_str).value

        return CustomAlien()


def get_source_dir():
    """Return absolute path to source directory."""
    return str(Path(__file__).parent)


class AlienDataTypeGenerator(int):
    def __new__(cls, depth_limit: int = 64):
        if isinstance(cls.MAX_DEPTH, type(0)):
            cls._base_gen = BaseGen(depth_limit=depth_limit)

        class CustomAlien(DataTypeGenerator[int]):
            MAX_DEPTH = 128 # Increased to handle deep recursion safely
            
            def __init__(self):
                self._base_gen = BaseGen(depth_limit=depth_limit)

            @classmethod
            def generate(cls, input_str: str) -> int:
                return cls().generate_from_string(input_str).value

        return CustomAlien()


def get_source_dir():
    """Return absolute path to source directory."""
    return str(Path(__file__).parent)


class AlienDataTypeGenerator(int):
    def __new__(cls, depth_limit: int = 64):
        if isinstance(cls.MAX_DEPTH, type(0)):
            cls._base_gen = BaseGen(depth_limit=depth_limit)

        class CustomAlien(DataTypeGenerator[int]):
            MAX_DEPTH = 128 # Increased to handle deep recursion safely
            
            def __init__(self):
                self._base_gen = BaseGen(depth_limit=depth_limit)

            @classmethod
            def generate(cls, input_str: str) -> int:
                return cls().generate_from_string(input_str).value

        return CustomAlien()


def get_source_dir():
    """Return absolute path to source directory."""
    return str(Path(__file__).parent)


class AlienDataTypeGenerator(int):
    def __new__(cls, depth_limit: int = 64):
        if isinstance(cls.MAX_DEPTH, type(0)):
            cls._base_gen = BaseGen(depth_limit=depth_limit)

        class CustomAlien(DataTypeGenerator[int]):
            MAX_DEPTH = 128 # Increased to handle deep recursion safely
            
            def __init__(self):
                self._base_gen = BaseGen(depth_limit=depth_limit)

            @classmethod
            def generate(cls, input_str: str) -> int:
                return cls().generate_from_string(input_str).value

        return CustomAlien()


def get_source_dir():
    """Return absolute path to source directory."""
    return str(Path(__file__).parent)


class AlienDataTypeGenerator(int):
    def __new__(cls, depth_limit: int = 64):
        if isinstance(cls.MAX_DEPTH, type(0)):
            cls._base_gen = BaseGen(depth_limit=depth_limit)

        class CustomAlien(DataTypeGenerator[int]):
            MAX_DEPTH = 128 # Increased to handle deep recursion safely
            
            def __init__(self):
                self._base_gen = BaseGen(depth_limit=depth_limit)

            @classmethod
            def generate(cls, input_str: str) -> int:
                return cls().generate_from_string(input_str).value

        return CustomAlien()


def get_source_dir():
    """Return absolute path to source directory."""
