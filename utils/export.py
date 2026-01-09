"""
Export utilities for STL/STEP formats
"""
# Removed export_3mf as it is not available in all build123d versions
from build123d import Part, export_stl as b3d_export_stl, export_step as b3d_export_step
import os


def export_stl(part: Part, filename: str):
    """Export a part to STL format."""
    if not filename.endswith('.stl'):
        filename += '.stl'
    
    b3d_export_stl(part, filename)
    print(f"Exported to {filename}")


def export_step(part: Part, filename: str):
    """Export a part to STEP format."""
    if not filename.endswith('.step'):
        filename += '.step'
    
    b3d_export_step(part, filename)
    print(f"Exported to {filename}")


def export_all_formats(part: Part, base_filename: str):
    """Export a part to all supported formats."""
    # Ensure directory exists if path is provided
    directory = os.path.dirname(base_filename)
    if directory and not os.path.exists(directory):
        os.makedirs(directory)

    try:
        export_stl(part, base_filename + '.stl')
    except Exception as e:
        print(f"Failed to export STL: {e}")

    try:
        export_step(part, base_filename + '.step')
    except Exception as e:
        print(f"Failed to export STEP: {e}")