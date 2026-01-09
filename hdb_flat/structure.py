"""
Core structural elements: walls, floors, ceilings
"""
from build123d import *
import config


def create_wall(width: float, height: float, thickness: float = None) -> Part:
    """Create a wall with specified dimensions."""
    if thickness is None:
        thickness = config.WALL_THICKNESS
    
    with BuildPart() as wall:
        Box(width, thickness, height)
    
    return wall.part


def create_wall_with_opening(
    width: float,
    height: float,
    opening_width: float,
    opening_height: float,
    opening_position: float,  # Position along the wall (0 to width)
    opening_bottom: float,    # Distance from bottom
    thickness: float = None
) -> Part:
    """Create a wall with an opening (door or window)."""
    if thickness is None:
        thickness = config.WALL_THICKNESS
    
    with BuildPart() as wall:
        # Main wall
        Box(width, thickness, height)
        
        # Create opening
        with BuildPart() as opening:
            Box(opening_width, thickness + 10, opening_height)
        
        # Position and subtract opening
        wall.part = wall.part - opening.part.move(Location(
            (opening_position - width/2, 0, opening_bottom + opening_height/2)
        ))
    
    return wall.part


def create_floor(width: float, depth: float, thickness: float = 100) -> Part:
    """Create a floor slab."""
    with BuildPart() as floor:
        Box(width, depth, thickness)
    
    return floor.part


def create_ceiling(width: float, depth: float, thickness: float = 100) -> Part:
    """Create a ceiling slab."""
    with BuildPart() as ceiling:
        Box(width, depth, thickness)
    
    return ceiling.part


def create_room_structure(
    width: float,
    depth: float,
    height: float,
    door_openings: list = None,
    window_openings: list = None
) -> Part:
    """
    Create a complete room structure with walls, floor, and ceiling.
    
    Args:
        width: Room width
        depth: Room depth
        height: Room height (ceiling height)
        door_openings: List of dicts with 'wall' (0-3), 'position', 'width', 'height'
        window_openings: List of dicts with 'wall' (0-3), 'position', 'width', 'height'
    
    Returns:
        Combined part with all structural elements
    """
    if door_openings is None:
        door_openings = []
    if window_openings is None:
        window_openings = []
    
    parts = []
    
    # Floor
    floor = create_floor(width, depth)
    parts.append(floor)
    
    # Ceiling
    ceiling = create_ceiling(width, depth)
    parts.append(ceiling.move(Location((0, 0, height))))
    
    # Four walls
    wall_thickness = config.WALL_THICKNESS
    
    # Wall 0: Front (positive Y)
    wall0 = create_wall(width, height, wall_thickness)
    # Apply openings
    for opening in door_openings + window_openings:
        if opening.get('wall') == 0:
            wall0 = create_wall_with_opening(
                width, height,
                opening['width'], opening['height'],
                opening['position'], opening.get('bottom', 0),
                wall_thickness
            )
            break
    parts.append(wall0.move(Location((0, depth/2, height/2))))
    
    # Wall 1: Right (positive X)
    wall1 = create_wall(depth, height, wall_thickness)
    for opening in door_openings + window_openings:
        if opening.get('wall') == 1:
            wall1 = create_wall_with_opening(
                depth, height,
                opening['width'], opening['height'],
                opening['position'], opening.get('bottom', 0),
                wall_thickness
            )
            break
    parts.append(wall1.move(Location((width/2, 0, height/2), (0, 0, 90))))
    
    # Wall 2: Back (negative Y)
    wall2 = create_wall(width, height, wall_thickness)
    for opening in door_openings + window_openings:
        if opening.get('wall') == 2:
            wall2 = create_wall_with_opening(
                width, height,
                opening['width'], opening['height'],
                opening['position'], opening.get('bottom', 0),
                wall_thickness
            )
            break
    parts.append(wall2.move(Location((0, -depth/2, height/2), (0, 0, 180))))
    
    # Wall 3: Left (negative X)
    wall3 = create_wall(depth, height, wall_thickness)
    for opening in door_openings + window_openings:
        if opening.get('wall') == 3:
            wall3 = create_wall_with_opening(
                depth, height,
                opening['width'], opening['height'],
                opening['position'], opening.get('bottom', 0),
                wall_thickness
            )
            break
    parts.append(wall3.move(Location((-width/2, 0, height/2), (0, 0, -90))))
    
    # Combine all parts into a Compound
    all_shapes = []
    for part in parts:
        # Check for single shape objects (they usually have a move method)
        if hasattr(part, "move"):
            all_shapes.append(part)
        # Check for lists/iterables (like ShapeList)
        elif isinstance(part, (list, tuple)) or hasattr(part, "__iter__"):
            all_shapes.extend(part)
        else:
            all_shapes.append(part)
            
    if not all_shapes:
        with BuildPart() as empty:
            pass
        return empty.part
        
    return Part(Compound(children=all_shapes))