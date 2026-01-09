"""
Door fixtures
"""
from build123d import *
import config


def create_door(width: float = None, height: float = None, thickness: float = 40) -> Part:
    """Create a door."""
    if width is None:
        width = config.DOOR_WIDTH
    if height is None:
        height = config.DOOR_HEIGHT
    
    with BuildPart() as door:
        # Door panel
        Box(width, thickness, height)
        
        # Door handle
        handle_radius = 15
        handle_length = 100
        with BuildPart() as handle:
            Cylinder(handle_radius, handle_length, rotation=(90, 0, 0))
        
        door.part = door.part + handle.part.move(Location((width/2 - 50, thickness/2 + 20, height/2)))
    
    return door.part


def create_door_frame(width: float = None, height: float = None, thickness: float = None) -> Part:
    """Create a door frame."""
    if width is None:
        width = config.DOOR_WIDTH
    if height is None:
        height = config.DOOR_HEIGHT
    if thickness is None:
        thickness = config.DOOR_FRAME_THICKNESS
    
    frame_depth = config.WALL_THICKNESS
    
    with BuildPart() as frame:
        # Top frame
        with BuildPart() as top:
            Box(width + 2*thickness, frame_depth, thickness)
        frame.part = top.part.move(Location((0, 0, height + thickness/2)))
        
        # Side frames
        with BuildPart() as side1:
            Box(thickness, frame_depth, height)
        with BuildPart() as side2:
            Box(thickness, frame_depth, height)
        frame.part = frame.part + side1.part.move(Location((-width/2 - thickness/2, 0, height/2)))
        frame.part = frame.part + side2.part.move(Location((width/2 + thickness/2, 0, height/2)))
    
    return frame.part
