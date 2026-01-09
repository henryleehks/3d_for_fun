"""
Kitchen and home appliances
"""
from build123d import *
import config


def create_refrigerator(width: float = 600, depth: float = 650, height: float = 1800) -> Part:
    """Create a refrigerator."""
    with BuildPart() as fridge:
        # Main body
        Box(width, depth, height)
        
        # Door
        door_thickness = 30
        with BuildPart() as door:
            Box(width, door_thickness, height * 0.9)
        fridge.part = fridge.part + door.part.move(Location((0, -depth/2 + door_thickness/2, height * 0.05)))
        
        # Handle
        handle_width = 200
        handle_height = 30
        handle_depth = 20
        with BuildPart() as handle:
            Box(handle_width, handle_depth, handle_height)
        fridge.part = fridge.part + handle.part.move(Location(
            (width/2 - 50, -depth/2 + door_thickness + handle_depth/2, height * 0.4)
        ))
    
    return fridge.part


def create_stove(width: float = 600, depth: float = 600, height: float = 850) -> Part:
    """Create a stove/cooktop."""
    with BuildPart() as stove:
        # Main body
        Box(width, depth, height)
        
        # Cooktop surface
        cooktop_thickness = 20
        with BuildPart() as cooktop:
            Box(width, depth, cooktop_thickness)
        stove.part = stove.part + cooktop.part.move(Location((0, 0, height - cooktop_thickness/2)))
        
        # Burners
        burner_radius = 100
        burner_height = 10
        for x_pos in [-width/4, width/4]:
            for y_pos in [-depth/4, depth/4]:
                with BuildPart() as burner:
                    Cylinder(burner_radius, burner_height)
                stove.part = stove.part + burner.part.move(Location(
                    (x_pos, y_pos, height - cooktop_thickness + burner_height/2)
                ))
        
        # Control panel
        control_height = 100
        with BuildPart() as control:
            Box(width * 0.6, depth * 0.3, control_height)
        stove.part = stove.part + control.part.move(Location(
            (0, depth/2 - depth*0.15, height - cooktop_thickness - control_height/2)
        ))
    
    return stove.part


def create_sink(width: float = 600, depth: float = 500, height: float = 200) -> Part:
    """Create a kitchen sink."""
    with BuildPart() as sink:
        # Outer body
        Box(width, depth, height)
        
        # Sink basin (subtract from top)
        basin_width = width - 100
        basin_depth = depth - 100
        basin_height = height - 50
        
        with BuildPart() as basin:
            Box(basin_width, basin_depth, basin_height + 10)
        
        sink.part = sink.part - basin.part.move(Location((0, 0, height/2)))
        
        # Faucet
        faucet_base_width = 80
        faucet_base_depth = 80
        faucet_base_height = 30
        faucet_pipe_radius = 15
        faucet_pipe_height = 150
        
        with BuildPart() as faucet_base:
            Box(faucet_base_width, faucet_base_depth, faucet_base_height)
        with BuildPart() as faucet_pipe:
            Cylinder(faucet_pipe_radius, faucet_pipe_height)
        sink.part = sink.part + faucet_base.part.move(Location((0, depth/2 - 50, height - faucet_base_height/2)))
        sink.part = sink.part + faucet_pipe.part.move(Location((0, depth/2 - 50, height + faucet_pipe_height/2)))
    
    return sink.part


def create_washing_machine(width: float = 600, depth: float = 600, height: float = 850) -> Part:
    """Create a washing machine."""
    with BuildPart() as washer:
        # Main body
        Box(width, depth, height)
        
        # Door (front loading)
        door_radius = 200
        door_thickness = 30
        with BuildPart() as door:
            Cylinder(door_radius, door_thickness)
        washer.part = washer.part + door.part.move(Location((0, -depth/2 + door_thickness/2, height/2)))
        
        # Control panel
        control_width = width * 0.7
        control_depth = 100
        control_height = 150
        with BuildPart() as control:
            Box(control_width, control_depth, control_height)
        washer.part = washer.part + control.part.move(Location((0, depth/2 - control_depth/2, height - control_height/2)))
    
    return washer.part


def create_microwave(width: float = 500, depth: float = 400, height: float = 300) -> Part:
    """Create a microwave oven."""
    with BuildPart() as microwave:
        # Main body
        Box(width, depth, height)
        
        # Door
        door_thickness = 20
        with BuildPart() as door:
            Box(width, door_thickness, height * 0.9)
        microwave.part = microwave.part + door.part.move(Location((0, -depth/2 + door_thickness/2, 0)))
        
        # Control panel
        control_height = 80
        with BuildPart() as control:
            Box(width * 0.8, depth * 0.3, control_height)
        microwave.part = microwave.part + control.part.move(Location((0, depth/2 - depth*0.15, height - control_height/2)))
        
        # Handle
        handle_width = 150
        handle_depth = 30
        handle_height = 20
        with BuildPart() as handle:
            Box(handle_width, handle_depth, handle_height)
        microwave.part = microwave.part + handle.part.move(Location((0, -depth/2 + door_thickness + handle_depth/2, 0)))
    
    return microwave.part


def create_toilet(width: float = 400, depth: float = 600, height: float = 750) -> Part:
    """Create a toilet."""
    with BuildPart() as toilet:
        # Tank
        tank_width = width
        tank_depth = 300
        tank_height = 400
        with BuildPart() as tank:
            Box(tank_width, tank_depth, tank_height)
        toilet.part = tank.part.move(Location((0, -depth/2 + tank_depth/2, height - tank_height/2)))
        
        # Bowl base
        bowl_width = width
        bowl_depth = depth - tank_depth
        bowl_height = 300
        with BuildPart() as bowl_base:
            Box(bowl_width, bowl_depth, bowl_height)
        toilet.part = toilet.part + bowl_base.part.move(Location((0, depth/2 - bowl_depth/2, bowl_height/2)))
        
        # Bowl (subtract from base)
        bowl_inner_width = bowl_width - 100
        bowl_inner_depth = bowl_depth - 100
        bowl_inner_height = bowl_height - 50
        
        with BuildPart() as bowl_cavity:
            Box(bowl_inner_width, bowl_inner_depth, bowl_inner_height + 10)
        
        toilet.part = toilet.part - bowl_cavity.part.move(Location((0, depth/2 - bowl_depth/2, bowl_height/2)))
        
        # Seat
        seat_thickness = 30
        with BuildPart() as seat:
            Box(bowl_width - 50, bowl_depth - 50, seat_thickness)
        toilet.part = toilet.part + seat.part.move(Location((0, depth/2 - bowl_depth/2, bowl_height + seat_thickness/2)))
    
    return toilet.part
