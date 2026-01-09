"""
Storage furniture: wardrobes, cabinets, shelves
"""
from build123d import *
import config


def create_wardrobe(width: float = None, depth: float = None, height: float = None) -> Part:
    """Create a wardrobe."""
    if width is None:
        width = config.WARDROBE_WIDTH
    if depth is None:
        depth = config.WARDROBE_DEPTH
    if height is None:
        height = config.WARDROBE_HEIGHT
    
    with BuildPart() as wardrobe:
        # Main body
        Box(width, depth, height)
        
        # Top section (shelf)
        shelf_thickness = 30
        with BuildPart() as shelf:
            Box(width, depth, shelf_thickness)
        wardrobe.part = wardrobe.part + shelf.part.move(Location((0, 0, height - shelf_thickness/2)))
        
        # Optional: Add door frame details
        door_frame_thickness = 20
        # Vertical dividers
        with BuildPart() as divider1:
            Box(door_frame_thickness, depth, height - shelf_thickness)
        with BuildPart() as divider2:
            Box(door_frame_thickness, depth, height - shelf_thickness)
        wardrobe.part = wardrobe.part + divider1.part.move(Location((-width/3, 0, (height - shelf_thickness)/2)))
        wardrobe.part = wardrobe.part + divider2.part.move(Location((width/3, 0, (height - shelf_thickness)/2)))
    
    return wardrobe.part


def create_cabinet(width: float, depth: float, height: float) -> Part:
    """Create a base cabinet."""
    with BuildPart() as cabinet:
        # Main body
        Box(width, depth, height)
        
        # Top surface
        top_thickness = 30
        with BuildPart() as top:
            Box(width, depth, top_thickness)
        cabinet.part = cabinet.part + top.part.move(Location((0, 0, height - top_thickness/2)))
        
        # Optional: Add door
        door_thickness = 20
        door_gap = 5
        with BuildPart() as door:
            Box(width - 2*door_gap, door_thickness, height - top_thickness - 2*door_gap)
        cabinet.part = cabinet.part + door.part.move(Location((0, -depth/2 + door_thickness/2, (height - top_thickness)/2)))
    
    return cabinet.part


def create_shelf(width: float, depth: float, height: float, num_shelves: int = 3) -> Part:
    """Create a shelf unit."""
    shelf_thickness = 20
    shelf_spacing = (height - shelf_thickness) / num_shelves
    
    with BuildPart() as shelf:
        # Side panels
        side_thickness = 20
        with BuildPart() as side1:
            Box(side_thickness, depth, height)
        with BuildPart() as side2:
            Box(side_thickness, depth, height)
        shelf.part = side1.part.move(Location((-width/2 + side_thickness/2, 0, height/2)))
        shelf.part = shelf.part + side2.part.move(Location((width/2 - side_thickness/2, 0, height/2)))
        
        # Back panel
        back_thickness = 10
        with BuildPart() as back:
            Box(width, back_thickness, height)
        shelf.part = shelf.part + back.part.move(Location((0, -depth/2 + back_thickness/2, height/2)))
        
        # Shelves
        for i in range(num_shelves):
            shelf_y = -height/2 + shelf_thickness/2 + (i + 1) * shelf_spacing
            with BuildPart() as shelf_panel:
                Box(width - 2*side_thickness, depth - back_thickness, shelf_thickness)
            shelf.part = shelf.part + shelf_panel.part.move(Location(
                (0, -depth/2 + back_thickness + (depth - back_thickness)/2, shelf_y)
            ))
    
    return shelf.part
