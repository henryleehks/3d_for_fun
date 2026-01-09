# HDB Flat 3D Model with build123d

A comprehensive 3D model of a Singapore HDB flat interior built using build123d, showcasing parametric 3D modeling capabilities for architectural design.

## Features

- Full flat layout with all rooms (living room, bedrooms, kitchen, bathrooms)
- Comprehensive interior details including furniture, fixtures, and appliances
- Parametric design with configurable dimensions
- Modular architecture for easy customization
- 3D visualization with PyVista
- Export capabilities to STL/STEP formats

## Installation

```bash
pip install -r requirements.txt
```

## Usage

```bash
python main.py
```

This will generate the 3D model and open an interactive viewer.

## Project Structure

- `config.py`: Configuration for flat dimensions and parameters
- `hdb_flat/structure.py`: Core structural elements (walls, floors, ceilings)
- `hdb_flat/rooms/`: Room modules with furniture and fixtures
- `hdb_flat/furniture/`: Parametric furniture components
- `hdb_flat/fixtures/`: Doors, windows, and lighting
- `hdb_flat/appliances.py`: Kitchen and home appliances
- `utils/visualization.py`: PyVista rendering utilities
- `utils/export.py`: Export to STL/STEP formats

## Typical HDB Flat Layout

The model represents a 4-room HDB flat (~90-100 sqm) with:
- Living room (~20 sqm)
- Master bedroom (~12 sqm)
- 2 additional bedrooms (~9 sqm each)
- Kitchen (~8 sqm)
- 2 bathrooms (~4 sqm each)
- Common corridor/entrance area
