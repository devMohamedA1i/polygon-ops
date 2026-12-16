"""Polygon containment, winding, centroid, and area."""

from .core import (
    centroid,
    orientation,
    perimeter_m,
    point_in_polygon,
    signed_area,
    spherical_area,
    winding_number,
)

__version__ = "0.1.0"
__all__ = [
    "centroid",
    "orientation",
    "perimeter_m",
    "point_in_polygon",
    "signed_area",
    "spherical_area",
    "winding_number",
]
