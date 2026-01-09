"""
Bedroom module
"""
from build123d import *
import config
from hdb_flat.rooms.common import create_room_base
from hdb_flat.furniture.beds import create_bed, create_study_desk
from hdb_flat.furniture.storage import create_wardrobe
from hdb_flat.furniture.seating import create_chair
from hdb_flat.fixtures.windows import create_window
from hdb_flat.fixtures.lighting import create_ceiling_light, create_table_lamp


def create_bedroom(width: float = None, depth: float = None, height: float = None, 
                  is_master: bool = False) -> Part:
    """Create a complete bedroom with furniture and fixtures."""
    if width is None:
        width = config.MASTER_BEDROOM_WIDTH if is_master else config.BEDROOM_WIDTH
    if depth is None:
        depth = config.MASTER_BEDROOM_DEPTH if is_master else config.BEDROOM_DEPTH
    if height is None:
        height = config.CEILING_HEIGHT
    
    # Define openings
    door_openings = [
        {'wall': 1, 'position': depth/2, 'width': config.DOOR_WIDTH, 'height': config.DOOR_HEIGHT, 'bottom': 0}
    ]
    window_openings = [
        {'wall': 0, 'position': width/2, 'width': 1500, 'height': config.WINDOW_HEIGHT, 'bottom': config.WINDOW_SILL_HEIGHT}
    ]
    
    # Create room structure
    room = create_room_base(width, depth, height, door_openings, window_openings)
    
    # Add furniture
    parts = [room]
    
    # Bed (against one wall)
    bed = create_bed()
    parts.append(bed.move(Location((0, -depth/2 + config.BED_DEPTH/2 + 200, config.BED_HEIGHT/2))))
    
    # Wardrobe (against another wall)
    wardrobe = create_wardrobe()
    parts.append(wardrobe.move(Location((width/2 - config.WARDROBE_DEPTH/2 - 200, 0, config.WARDROBE_HEIGHT/2))))
    
    # Study desk (if master bedroom or larger room)
    if is_master or width > 3000:
        desk = create_study_desk()
        chair = create_chair()
        parts.append(desk.move(Location((-width/2 + 800, depth/2 - 600, 375))))  # height = 750/2
        parts.append(chair.move(Location((-width/2 + 800, depth/2 - 1200, 450))))  # height = 900/2
    
    # Ceiling light
    light = create_ceiling_light(diameter=250)
    parts.append(light.move(Location((0, 0, height - 50))))
    
    # Table lamp (on desk or side table)
    if is_master or width > 3000:
        lamp = create_table_lamp()
        parts.append(lamp.move(Location((-width/2 + 800, depth/2 - 600, 750 + 200))))  # desk height + lamp base
    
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