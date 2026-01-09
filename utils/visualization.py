"""
Visualization utilities using PyVista
"""
import pyvista as pv
from build123d import Part
import numpy as np
import config


def part_to_mesh(part: Part) -> pv.PolyData:
    """Convert a build123d Part to a PyVista mesh."""
    try:
        # Try to get tessellated mesh from the part
        # build123d parts have a tessellate() method that returns (vertices, faces)
        # Added tolerance=0.01 (mm) for visualization smoothing
        mesh_data = part.tessellate(tolerance=0.01)
        
        # Extract vertices and faces
        # Convert build123d Vector objects to list of tuples of floats
        # This fixes the "Object arrays are not supported" TypeError
        vertices = np.array([tuple(v) for v in mesh_data[0]])
        faces = mesh_data[1]
        
        # PyVista expects faces in a specific format: [n, v1, v2, ..., vn, ...]
        # where n is the number of vertices in the face
        if len(faces) > 0:
            # Flatten faces array and prepend vertex count for each face
            faces_pv = []
            for face in faces:
                if len(face) > 0:
                    faces_pv.append(len(face))
                    faces_pv.extend(face)
            
            # Create PyVista mesh
            if len(faces_pv) > 0:
                mesh = pv.PolyData(vertices, faces_pv)
            else:
                mesh = pv.PolyData(vertices)
        else:
            # If no faces, create point cloud
            mesh = pv.PolyData(vertices)
    except AttributeError:
        # Fallback: try to export to STL and read it back
        # This is a workaround if tessellate() is not available
        try:
            import tempfile
            import os
            with tempfile.NamedTemporaryFile(suffix='.stl', delete=False) as tmp:
                tmp_name = tmp.name
            part.export_stl(tmp_name)
            mesh = pv.read(tmp_name)
            os.unlink(tmp_name)
        except Exception as e:
            # Last resort: create empty mesh
            print(f"Warning: Could not convert part to mesh: {e}")
            mesh = pv.PolyData()
    
    return mesh


def visualize_part(part: Part, color: tuple = None, opacity: float = 1.0, 
                   show_edges: bool = False) -> pv.Plotter:
    """Visualize a single part."""
    plotter = pv.Plotter()
    mesh = part_to_mesh(part)
    
    if color is None:
        color = (0.8, 0.8, 0.8)
    
    plotter.add_mesh(mesh, color=color, opacity=opacity, show_edges=show_edges)
    plotter.show_axes()
    plotter.show_grid()
    
    return plotter


def visualize_multiple_parts(parts: list, colors: list = None, 
                             opacities: list = None, show_edges: bool = False) -> pv.Plotter:
    """Visualize multiple parts in the same scene."""
    plotter = pv.Plotter()
    
    if colors is None:
        colors = [(0.8, 0.8, 0.8)] * len(parts)
    if opacities is None:
        opacities = [1.0] * len(parts)
    
    for i, part in enumerate(parts):
        if part is not None:
            mesh = part_to_mesh(part)
            color = colors[i] if i < len(colors) else (0.8, 0.8, 0.8)
            opacity = opacities[i] if i < len(opacities) else 1.0
            plotter.add_mesh(mesh, color=color, opacity=opacity, show_edges=show_edges)
    
    plotter.show_axes()
    plotter.show_grid()
    
    return plotter


def visualize_flat(flat_part: Part, color_map: dict = None) -> pv.Plotter:
    """Visualize the complete flat with color coding."""
    plotter = pv.Plotter()
    
    # Default color map
    if color_map is None:
        color_map = {
            'structure': config.COLOR_WALL,
            'furniture': config.COLOR_FURNITURE,
            'appliance': config.COLOR_APPLIANCE,
            'default': (0.8, 0.8, 0.8)
        }
    
    # Convert and display
    mesh = part_to_mesh(flat_part)
    plotter.add_mesh(mesh, color=color_map.get('default', (0.8, 0.8, 0.8)))
    
    plotter.show_axes()
    plotter.show_grid()
    plotter.camera_position = 'iso'  # Isometric view
    
    return plotter


def interactive_view(plotter: pv.Plotter):
    """Display the plotter interactively."""
    plotter.show()


def save_screenshot(plotter: pv.Plotter, filename: str):
    """Save a screenshot of the plotter."""
    plotter.screenshot(filename)