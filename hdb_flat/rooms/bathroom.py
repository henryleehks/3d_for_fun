"""
Bathroom module
"""
from build123d import *
import config
from hdb_flat.rooms.common import create_room_base
from hdb_flat.appliances import create_toilet, create_sink
from hdb_flat.furniture.storage import create_cabinet
from hdb_flat.fixtures.lighting import create_ceiling_light


def create_shower(width: float = 800, depth: float = 800, height: float = 2000) -> Part:
    """Create a shower stall."""
    with BuildPart() as shower:
        # Base
        Box(width, depth, 100)
        
        # Walls (three sides)
        wall_thickness = 50
        with BuildPart() as wall1:
            Box(wall_thickness, depth, height)
        with BuildPart() as wall2:
            Box(width, wall_thickness, height)
        with BuildPart() as wall3:
            Box(wall_thickness, depth, height)
        shower.part = shower.part + wall1.part.move(Location((-width/2 + wall_thickness/2, 0, height/2)))
        shower.part = shower.part + wall2.part.move(Location((0, -depth/2 + wall_thickness/2, height/2)))
        shower.part = shower.part + wall3.part.move(Location((width/2 - wall_thickness/2, 0, height/2)))
    
    return shower.part


def create_bathroom(width: float = None, depth: float = None, height: float = None) -> Part:
    """Create a complete bathroom with fixtures."""
    if width is None:
        width = config.BATHROOM_WIDTH
    if depth is None:
        depth = config.BATHROOM_DEPTH
    if height is None:
        height = config.CEILING_HEIGHT
    
    # Define openings
    door_openings = [
        {'wall': 1, 'position': depth/2, 'width': config.DOOR_WIDTH, 'height': config.DOOR_HEIGHT, 'bottom': 0}
    ]
    
    # Create room structure
    room = create_room_base(width, depth, height, door_openings, [])
    
    # Add fixtures
    parts = [room]
    
    # Toilet
    toilet = create_toilet()
    parts.append(toilet.move(Location((-width/2 + 400, depth/2 - 400, 375))))
    
    # Sink with cabinet
    sink = create_sink(500, 400, 200)
    sink_cabinet = create_cabinet(500, 400, 600)
    parts.append(sink_cabinet.move(Location((width/2 - 400, -depth/2 + 300, 300))))
    parts.append(sink.move(Location((width/2 - 400, -depth/2 + 300, 700))))
    
    # Shower
    shower = create_shower()
    parts.append(shower.move(Location((0, depth/2 - 500, 1000))))
    
    # Mirror (above sink)
    mirror_width = 600
    mirror_height = 800
    mirror_thickness = 10
    with BuildPart() as mirror:
        Box(mirror_width, mirror_thickness, mirror_height)
    parts.append(mirror.part.move(Location((width/2 - 400, -depth/2 + 300, 1100))))
    
    # Ceiling light
    light = create_ceiling_light(diameter=200)
    parts.append(light.move(Location((0, 0, height - 50))))
    
    # Combine all parts into a Compound
    all_shapes = []
    for part in parts:
        if hasattr(part, "move"):
            all_shapes.append(part)
        elif isinstance(part, (list, tuple)) or hasattr(part, "__iter__"):
            all_shapes.extend(part)
        else:
            all_shapes.append(part)
            
    if not all_shapes:
        with BuildPart() as empty:
            pass
        return empty.part
        
    return Part(Compound(children=all_shapes))