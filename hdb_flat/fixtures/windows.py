"""
Window fixtures
"""
from build123d import *
import config


def create_window(width: float = 1500, height: float = None, depth: float = 200) -> Part:
    """Create a window with frame and glass."""
    if height is None:
        height = config.WINDOW_HEIGHT
    
    frame_thickness = config.WINDOW_FRAME_THICKNESS
    glass_thickness = 5
    
    with BuildPart() as window:
        # Outer frame
        Box(width, depth, height)
        
        # Inner frame (subtract for glass area)
        inner_width = width - 2*frame_thickness
        inner_height = height - 2*frame_thickness
        
        with BuildPart() as inner_frame:
            Box(inner_width, depth + 10, inner_height)
        
        window.part = window.part - inner_frame.part
        
        # Glass panes
        with BuildPart() as glass:
            Box(inner_width, glass_thickness, inner_height)
        window.part = window.part + glass.part.move(Location((0, -depth/2 + glass_thickness/2, 0)))
    
    return window.part


def create_window_frame(width: float = 1500, height: float = None) -> Part:
    """Create a window frame (for wall mounting)."""
    if height is None:
        height = config.WINDOW_HEIGHT
    
    frame_thickness = config.WINDOW_FRAME_THICKNESS
    frame_depth = config.WALL_THICKNESS
    
    with BuildPart() as frame:
        # Outer frame
        Box(width + 2*frame_thickness, frame_depth, height + 2*frame_thickness)
        
        # Inner opening
        with BuildPart() as opening:
            Box(width, frame_depth + 10, height)
        
        frame.part = frame.part - opening.part
    
    return frame.part
