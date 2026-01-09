"""
Kitchen module
"""
from build123d import *
import config
from hdb_flat.rooms.common import create_room_base
from hdb_flat.furniture.storage import create_cabinet
from hdb_flat.appliances import create_refrigerator, create_stove, create_sink, create_microwave
from hdb_flat.fixtures.lighting import create_ceiling_light


def create_kitchen(width: float = None, depth: float = None, height: float = None) -> Part:
    """Create a complete kitchen with cabinets, appliances, and fixtures."""
    if width is None:
        width = config.KITCHEN_WIDTH
    if depth is None:
        depth = config.KITCHEN_DEPTH
    if height is None:
        height = config.CEILING_HEIGHT
    
    # Define openings
    door_openings = [
        {'wall': 1, 'position': depth/2, 'width': config.DOOR_WIDTH, 'height': config.DOOR_HEIGHT, 'bottom': 0}
    ]
    window_openings = [
        {'wall': 0, 'position': width/2, 'width': 1200, 'height': config.WINDOW_HEIGHT, 'bottom': config.WINDOW_SILL_HEIGHT}
    ]
    
    # Create room structure
    room = create_room_base(width, depth, height, door_openings, window_openings)
    
    # Add furniture and appliances
    parts = [room]
    
    # Base cabinets along one wall
    cabinet_width = width * 0.6
    base_cabinet = create_cabinet(cabinet_width, config.CABINET_DEPTH, config.CABINET_HEIGHT)
    parts.append(base_cabinet.move(Location((0, -depth/2 + config.CABINET_DEPTH/2 + 200, config.CABINET_HEIGHT/2))))
    
    # Upper cabinets
    upper_cabinet = create_cabinet(cabinet_width, config.UPPER_CABINET_DEPTH, config.UPPER_CABINET_HEIGHT)
    parts.append(upper_cabinet.move(Location(
        (0, -depth/2 + config.UPPER_CABINET_DEPTH/2 + 200, 
         config.CABINET_HEIGHT + config.UPPER_CABINET_HEIGHT/2 + 100)
    )))
    
    # Sink
    sink = create_sink()
    parts.append(sink.move(Location((width/4, -depth/2 + config.CABINET_DEPTH/2 + 200, config.CABINET_HEIGHT + 100))))
    
    # Stove
    stove = create_stove()
    parts.append(stove.move(Location((-width/4, -depth/2 + config.CABINET_DEPTH/2 + 200, config.CABINET_HEIGHT + 425))))
    
    # Refrigerator
    fridge = create_refrigerator()
    parts.append(fridge.move(Location((width/2 - 400, 0, 900))))
    
    # Microwave (on counter or mounted)
    microwave = create_microwave()
    parts.append(microwave.move(Location((width/4, -depth/2 + config.CABINET_DEPTH + 300, config.CABINET_HEIGHT + 250))))
    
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