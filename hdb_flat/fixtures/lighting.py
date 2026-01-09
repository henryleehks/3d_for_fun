"""
Lighting fixtures
"""
from build123d import *


def create_ceiling_light(diameter: float = 300, height: float = 100) -> Part:
    """Create a ceiling light fixture."""
    with BuildPart() as light:
        # Main body (cylindrical)
        Cylinder(diameter/2, height)
        
        # Optional: Add decorative elements
        with BuildPart() as shade:
            Cylinder(diameter/2 - 20, height * 0.8)
        
        light.part = light.part - shade.part.move(Location((0, 0, height * 0.1)))
    
    return light.part


def create_table_lamp(base_diameter: float = 150, base_height: float = 50, 
                     shade_diameter: float = 200, shade_height: float = 180) -> Part:
    """Create a table lamp."""
    with BuildPart() as lamp:
        # Base
        Cylinder(base_diameter/2, base_height)
        
        # Stem
        stem_diameter = 30
        stem_height = 200
        with BuildPart() as stem:
            Cylinder(stem_diameter/2, stem_height)
        lamp.part = lamp.part + stem.part.move(Location((0, 0, base_height + stem_height/2)))
        
        # Shade (truncated cone)
        with BuildPart() as shade:
            # Create a truncated cone by subtracting a smaller cylinder from a larger one
            with BuildPart() as outer:
                Cylinder(shade_diameter/2, shade_height)
            with BuildPart() as inner:
                Cylinder(shade_diameter/2 - 20, shade_height + 10)
            shade.part = outer.part - inner.part.move(Location((0, 0, 0)))
        lamp.part = lamp.part + shade.part.move(Location((0, 0, base_height + stem_height + shade_height/2)))
    
    return lamp.part


def create_wall_sconce(width: float = 200, depth: float = 150, height: float = 300) -> Part:
    """Create a wall sconce light."""
    with BuildPart() as sconce:
        # Back plate
        plate_thickness = 10
        with BuildPart() as plate:
            Box(width, plate_thickness, height)
        sconce.part = plate.part.move(Location((0, -depth/2 + plate_thickness/2, 0)))
        
        # Light fixture
        fixture_depth = depth - plate_thickness
        with BuildPart() as fixture:
            Box(width * 0.8, fixture_depth, height * 0.6)
        sconce.part = sconce.part + fixture.part.move(Location((0, -depth/2 + plate_thickness + fixture_depth/2, height * 0.2)))
    
    return sconce.part
