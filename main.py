"""
Main entry point to generate and visualize the complete HDB flat
"""
from build123d import *
import config
from hdb_flat.rooms.living_room import create_living_room
from hdb_flat.rooms.bedroom import create_bedroom
from hdb_flat.rooms.kitchen import create_kitchen
from hdb_flat.rooms.bathroom import create_bathroom
from hdb_flat.structure import create_floor
from utils.visualization import visualize_flat, interactive_view
from utils.export import export_all_formats


def create_hdb_flat() -> Part:
    """Create a complete 4-room HDB flat layout."""
    
    # Room positions (relative to flat center)
    # Living room at center-front
    living_room_x = 0
    living_room_y = config.FLAT_DEPTH/2 - config.LIVING_ROOM_DEPTH/2
    
    # Master bedroom at back-left
    master_bedroom_x = -config.FLAT_WIDTH/2 + config.MASTER_BEDROOM_WIDTH/2
    master_bedroom_y = -config.FLAT_DEPTH/2 + config.MASTER_BEDROOM_DEPTH/2
    
    # Bedroom 2 at back-center
    bedroom2_x = 0
    bedroom2_y = -config.FLAT_DEPTH/2 + config.BEDROOM_DEPTH/2
    
    # Bedroom 3 at back-right
    bedroom3_x = config.FLAT_WIDTH/2 - config.BEDROOM_WIDTH/2
    bedroom3_y = -config.FLAT_DEPTH/2 + config.BEDROOM_DEPTH/2
    
    # Kitchen at front-right
    kitchen_x = config.FLAT_WIDTH/2 - config.KITCHEN_WIDTH/2
    kitchen_y = config.FLAT_DEPTH/2 - config.KITCHEN_DEPTH/2
    
    # Bathroom 1 (master) near master bedroom
    bathroom1_x = -config.FLAT_WIDTH/2 + config.BATHROOM_WIDTH/2
    bathroom1_y = -config.FLAT_DEPTH/2 + config.MASTER_BEDROOM_DEPTH + config.BATHROOM_DEPTH/2
    
    # Bathroom 2 (common) near kitchen
    bathroom2_x = config.FLAT_WIDTH/2 - config.BATHROOM_WIDTH/2
    bathroom2_y = config.FLAT_DEPTH/2 - config.KITCHEN_DEPTH - config.BATHROOM_DEPTH/2
    
    # Create all rooms
    parts = []
    
    # Base floor for entire flat
    base_floor = create_floor(config.FLAT_WIDTH, config.FLAT_DEPTH)
    parts.append(base_floor)
    
    # Living room
    living_room = create_living_room()
    parts.append(living_room.move(Location((living_room_x, living_room_y, 0))))
    
    # Master bedroom
    master_bedroom = create_bedroom(is_master=True)
    parts.append(master_bedroom.move(Location((master_bedroom_x, master_bedroom_y, 0))))
    
    # Bedroom 2
    bedroom2 = create_bedroom(is_master=False)
    parts.append(bedroom2.move(Location((bedroom2_x, bedroom2_y, 0))))
    
    # Bedroom 3
    bedroom3 = create_bedroom(is_master=False)
    parts.append(bedroom3.move(Location((bedroom3_x, bedroom3_y, 0))))
    
    # Kitchen
    kitchen = create_kitchen()
    parts.append(kitchen.move(Location((kitchen_x, kitchen_y, 0))))
    
    # Bathroom 1 (master)
    bathroom1 = create_bathroom()
    parts.append(bathroom1.move(Location((bathroom1_x, bathroom1_y, 0))))
    
    # Bathroom 2 (common)
    bathroom2 = create_bathroom()
    parts.append(bathroom2.move(Location((bathroom2_x, bathroom2_y, 0))))
    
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


def main():
    """Main function to generate and visualize the HDB flat."""
    print("Generating HDB flat 3D model...")
    
    # Create the flat
    flat = create_hdb_flat()
    
    print("Flat generated successfully!")
    print(f"Flat dimensions: {config.FLAT_WIDTH/1000:.1f}m x {config.FLAT_DEPTH/1000:.1f}m")
    
    # Visualize
    print("Opening 3D viewer...")
    plotter = visualize_flat(flat)
    interactive_view(plotter)
    
    # Optionally export
    export_choice = input("\nExport model to files? (y/n): ").lower().strip()
    if export_choice == 'y':
        base_name = input("Enter base filename (without extension): ").strip()
        if not base_name:
            base_name = "hdb_flat"
        export_all_formats(flat, base_name)
        print("Export complete!")


if __name__ == "__main__":
    main()