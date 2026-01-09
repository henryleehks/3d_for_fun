"""
Bed furniture
"""
from build123d import *
import config


def create_bed(width: float = None, depth: float = None, height: float = None) -> Part:
    """Create a bed."""
    if width is None:
        width = config.BED_WIDTH
    if depth is None:
        depth = config.BED_DEPTH
    if height is None:
        height = config.BED_HEIGHT
    
    mattress_thickness = 200
    bed_frame_height = height - mattress_thickness
    
    with BuildPart() as bed:
        # Mattress
        with BuildPart() as mattress:
            Box(width, depth, mattress_thickness)
        bed.part = mattress.part.move(Location((0, 0, bed_frame_height + mattress_thickness/2)))
        
        # Bed frame base
        frame_thickness = 50
        with BuildPart() as frame:
            Box(width, depth, frame_thickness)
        bed.part = bed.part + frame.part.move(Location((0, 0, frame_thickness/2)))
        
        # Headboard
        headboard_height = 800
        headboard_thickness = 50
        with BuildPart() as headboard:
            Box(width, headboard_thickness, headboard_height)
        bed.part = bed.part + headboard.part.move(Location((0, -depth/2 + headboard_thickness/2, headboard_height/2)))
        
        # Side rails
        rail_thickness = 30
        rail_height = bed_frame_height
        with BuildPart() as rail1:
            Box(rail_thickness, depth, rail_height)
        with BuildPart() as rail2:
            Box(rail_thickness, depth, rail_height)
        bed.part = bed.part + rail1.part.move(Location((-width/2 + rail_thickness/2, 0, rail_height/2)))
        bed.part = bed.part + rail2.part.move(Location((width/2 - rail_thickness/2, 0, rail_height/2)))
    
    return bed.part


def create_study_desk(width: float = 1200, depth: float = 600, height: float = 750) -> Part:
    """Create a study desk."""
    tabletop_thickness = 30
    
    with BuildPart() as desk:
        # Tabletop
        with BuildPart() as tabletop:
            Box(width, depth, tabletop_thickness)
        desk.part = tabletop.part.move(Location((0, 0, height - tabletop_thickness/2)))
        
        # Legs
        leg_thickness = 40
        leg_offset = 100
        
        # Four legs
        for x_pos, y_pos in [(-width/2 + leg_offset, -depth/2 + leg_offset),
                              (width/2 - leg_offset, -depth/2 + leg_offset),
                              (-width/2 + leg_offset, depth/2 - leg_offset),
                              (width/2 - leg_offset, depth/2 - leg_offset)]:
            with BuildPart() as leg:
                Box(leg_thickness, leg_thickness, height - tabletop_thickness)
            desk.part = desk.part + leg.part.move(Location((x_pos, y_pos, (height - tabletop_thickness)/2)))
    
    return desk.part
