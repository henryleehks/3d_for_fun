"""
Common utilities for room modules
"""
from build123d import *
from hdb_flat.structure import create_room_structure


def create_room_base(width: float, depth: float, height: float, 
                    door_openings: list = None, window_openings: list = None) -> Part:
    """Create a base room structure with walls, floor, and ceiling."""
    return create_room_structure(width, depth, height, door_openings, window_openings)
