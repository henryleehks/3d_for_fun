"""
Table furniture: dining tables, coffee tables
"""
from build123d import *
import config


def create_dining_table(width: float = None, depth: float = None, height: float = None) -> Part:
    """Create a dining table."""
    if width is None:
        width = config.DINING_TABLE_WIDTH
    if depth is None:
        depth = config.DINING_TABLE_DEPTH
    if height is None:
        height = config.DINING_TABLE_HEIGHT
    
    tabletop_thickness = 30
    
    with BuildPart() as table:
        # Tabletop
        with BuildPart() as tabletop:
            Box(width, depth, tabletop_thickness)
        table.part = tabletop.part.move(Location((0, 0, height - tabletop_thickness/2)))
        
        # Legs
        leg_thickness = 50
        leg_offset = 100
        
        # Four legs
        for x_pos, y_pos in [(-width/2 + leg_offset, -depth/2 + leg_offset),
                              (width/2 - leg_offset, -depth/2 + leg_offset),
                              (-width/2 + leg_offset, depth/2 - leg_offset),
                              (width/2 - leg_offset, depth/2 - leg_offset)]:
            with BuildPart() as leg:
                Box(leg_thickness, leg_thickness, height - tabletop_thickness)
            table.part = table.part + leg.part.move(Location((x_pos, y_pos, (height - tabletop_thickness)/2)))
    
    return table.part


def create_coffee_table(width: float = None, depth: float = None, height: float = None) -> Part:
    """Create a coffee table."""
    if width is None:
        width = config.COFFEE_TABLE_WIDTH
    if depth is None:
        depth = config.COFFEE_TABLE_DEPTH
    if height is None:
        height = config.COFFEE_TABLE_HEIGHT
    
    tabletop_thickness = 30
    
    with BuildPart() as table:
        # Tabletop
        with BuildPart() as tabletop:
            Box(width, depth, tabletop_thickness)
        table.part = tabletop.part.move(Location((0, 0, height - tabletop_thickness/2)))
        
        # Legs
        leg_thickness = 40
        leg_offset = 80
        
        # Four legs
        for x_pos, y_pos in [(-width/2 + leg_offset, -depth/2 + leg_offset),
                              (width/2 - leg_offset, -depth/2 + leg_offset),
                              (-width/2 + leg_offset, depth/2 - leg_offset),
                              (width/2 - leg_offset, depth/2 - leg_offset)]:
            with BuildPart() as leg:
                Box(leg_thickness, leg_thickness, height - tabletop_thickness)
            table.part = table.part + leg.part.move(Location((x_pos, y_pos, (height - tabletop_thickness)/2)))
    
    return table.part


def create_tv_console(width: float = 1800, depth: float = 400, height: float = 500) -> Part:
    """Create a TV console."""
    with BuildPart() as console:
        # Main body
        Box(width, depth, height)
        
        # Optional: Add shelf
        shelf_thickness = 20
        with BuildPart() as shelf:
            Box(width - 100, depth - 50, shelf_thickness)
        console.part = console.part + shelf.part.move(Location((0, 0, height * 0.4)))
    
    return console.part
