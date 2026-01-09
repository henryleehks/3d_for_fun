"""
Living room module
"""
from build123d import *
import config
from hdb_flat.rooms.common import create_room_base
from hdb_flat.furniture.seating import create_sofa
from hdb_flat.furniture.tables import create_coffee_table, create_tv_console, create_dining_table
from hdb_flat.furniture.storage import create_shelf
from hdb_flat.fixtures.windows import create_window
from hdb_flat.fixtures.lighting import create_ceiling_light


def create_living_room(width: float = None, depth: float = None, height: float = None) -> Part:
    """Create a complete living room with furniture and fixtures."""
    if width is None:
        width = config.LIVING_ROOM_WIDTH
    if depth is None:
        depth = config.LIVING_ROOM_DEPTH
    if height is None:
        height = config.CEILING_HEIGHT
    
    # Define openings
    door_openings = [
        {'wall': 1, 'position': depth/2, 'width': config.DOOR_WIDTH, 'height': config.DOOR_HEIGHT, 'bottom': 0}
    ]
    window_openings = [
        {'wall': 0, 'position': width/2, 'width': 2000, 'height': config.WINDOW_HEIGHT, 'bottom': config.WINDOW_SILL_HEIGHT}
    ]
    
    # Create room structure
    room = create_room_base(width, depth, height, door_openings, window_openings)
    
    # Add furniture
    parts = [room]
    
    # Sofa (against back wall)
    sofa = create_sofa()
    parts.append(sofa.move(Location((0, -depth/2 + config.SOFA_DEPTH/2 + 200, config.SOFA_HEIGHT/2))))
    
    # Coffee table (in front of sofa)
    coffee_table = create_coffee_table()
    parts.append(coffee_table.move(Location((0, -depth/2 + config.SOFA_DEPTH + 800, config.COFFEE_TABLE_HEIGHT/2))))
    
    # TV console (against front wall)
    tv_console = create_tv_console()
    parts.append(tv_console.move(Location((0, depth/2 - 200, 250))))  # height = 500/2 = 250
    
    # Dining table (in one corner)
    dining_table = create_dining_table()
    parts.append(dining_table.move(Location((width/2 - 1000, depth/2 - 1000, config.DINING_TABLE_HEIGHT/2))))
    
    # Shelf unit
    shelf = create_shelf(1200, 300, 1800, num_shelves=4)
    parts.append(shelf.move(Location((-width/2 + 600, -depth/2 + 200, 900))))
    
    # Ceiling light
    light = create_ceiling_light()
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