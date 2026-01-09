"""
Seating furniture: sofas, chairs
"""
from build123d import *
import config


def create_sofa(width: float = None, depth: float = None, height: float = None) -> Part:
    """Create a sofa."""
    if width is None:
        width = config.SOFA_WIDTH
    if depth is None:
        depth = config.SOFA_DEPTH
    if height is None:
        height = config.SOFA_HEIGHT
    
    with BuildPart() as sofa:
        # Base
        Box(width, depth, height * 0.3)
        
        # Backrest
        with BuildPart() as backrest:
            Box(width, depth * 0.3, height * 0.7)
        sofa.part = sofa.part + backrest.part.move(Location((0, -depth/2 + depth*0.15, height*0.5)))
        
        # Armrests
        armrest_width = depth * 0.4
        armrest_height = height * 0.8
        with BuildPart() as armrest1:
            Box(width * 0.15, armrest_width, armrest_height)
        with BuildPart() as armrest2:
            Box(width * 0.15, armrest_width, armrest_height)
        sofa.part = sofa.part + armrest1.part.move(Location((-width/2 + width*0.075, 0, armrest_height/2)))
        sofa.part = sofa.part + armrest2.part.move(Location((width/2 - width*0.075, 0, armrest_height/2)))
    
    return sofa.part


def create_chair(width: float = 450, depth: float = 450, height: float = 900) -> Part:
    """Create a chair."""
    seat_height = height * 0.4
    
    with BuildPart() as chair:
        # Seat
        with BuildPart() as seat:
            Box(width, depth, 50)
        chair.part = seat.part.move(Location((0, 0, seat_height)))
        
        # Backrest
        with BuildPart() as backrest:
            Box(width, 50, height * 0.5)
        chair.part = chair.part + backrest.part.move(Location((0, -depth/2 + 25, seat_height + height*0.25)))
        
        # Legs
        leg_thickness = 30
        leg_height = seat_height
        
        # Front legs
        with BuildPart() as leg1:
            Box(leg_thickness, leg_thickness, leg_height)
        with BuildPart() as leg2:
            Box(leg_thickness, leg_thickness, leg_height)
        chair.part = chair.part + leg1.part.move(Location((-width/2 + leg_thickness/2, depth/2 - leg_thickness/2, leg_height/2)))
        chair.part = chair.part + leg2.part.move(Location((width/2 - leg_thickness/2, depth/2 - leg_thickness/2, leg_height/2)))
        
        # Back legs
        with BuildPart() as leg3:
            Box(leg_thickness, leg_thickness, leg_height + height*0.5)
        with BuildPart() as leg4:
            Box(leg_thickness, leg_thickness, leg_height + height*0.5)
        chair.part = chair.part + leg3.part.move(Location((-width/2 + leg_thickness/2, -depth/2 + leg_thickness/2, (leg_height + height*0.5)/2)))
        chair.part = chair.part + leg4.part.move(Location((width/2 - leg_thickness/2, -depth/2 + leg_thickness/2, (leg_height + height*0.5)/2)))
    
    return chair.part
