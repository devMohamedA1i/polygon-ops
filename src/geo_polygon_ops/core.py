"""Polygon operations: containment, winding, centroid, and spherical area."""

from __future__ import annotations

import math

EARTH_RADIUS_M = 6371008.8


def _closed(ring):
    points = [(float(x), float(y)) for x, y in ring or []]
    if len(points) > 1 and points[0] == points[-1]:
        points = points[:-1]
    return points


def signed_area(ring):
    """Shoelace signed area (positive = counter-clockwise in x/y plane)."""
    points = _closed(ring)
    total = 0.0
    for i, (x1, y1) in enumerate(points):
        x2, y2 = points[(i + 1) % len(points)]
        total += x1 * y2 - x2 * y1
    return total / 2


def orientation(ring):
    area = signed_area(ring)
    if area > 0:
        return "counter-clockwise"
    if area < 0:
        return "clockwise"
    return "degenerate"


def centroid(ring):
    points = _closed(ring)
    area2 = 0.0
    cx = cy = 0.0
    for i, (x1, y1) in enumerate(points):
        x2, y2 = points[(i + 1) % len(points)]
        cross = x1 * y2 - x2 * y1
        area2 += cross
        cx += (x1 + x2) * cross
        cy += (y1 + y2) * cross
    if abs(area2) < 1e-12:
        if not points:
            return None
        return (
            round(sum(p[0] for p in points) / len(points), 12),
            round(sum(p[1] for p in points) / len(points), 12),
        )
    factor = 1 / (3 * area2)
    return (round(cx * factor, 12), round(cy * factor, 12))


def _on_segment(px, py, x1, y1, x2, y2):
    cross = (px - x1) * (y2 - y1) - (py - y1) * (x2 - x1)
    if abs(cross) > 1e-9:
        return False
    return (
        min(x1, x2) - 1e-9 <= px <= max(x1, x2) + 1e-9
        and min(y1, y2) - 1e-9 <= py <= max(y1, y2) + 1e-9
    )


def point_in_polygon(point, ring):
    """Ray casting; boundary points count as inside ('boundary' via helper)."""
    px, py = float(point[0]), float(point[1])
    points = _closed(ring)
    inside = False
    for i, (x1, y1) in enumerate(points):
        x2, y2 = points[(i + 1) % len(points)]
        if _on_segment(px, py, x1, y1, x2, y2):
            return True
        if (y1 > py) != (y2 > py):
            x_cross = x1 + (py - y1) * (x2 - x1) / (y2 - y1)
            if px < x_cross:
                inside = not inside
    return inside


def winding_number(point, ring):
    px, py = float(point[0]), float(point[1])
    points = _closed(ring)
    wn = 0
    for i, (x1, y1) in enumerate(points):
        x2, y2 = points[(i + 1) % len(points)]
        if y1 <= py:
            if y2 > py and (x2 - x1) * (py - y1) - (px - x1) * (y2 - y1) > 0:
                wn += 1
        elif y2 <= py and (x2 - x1) * (py - y1) - (px - x1) * (y2 - y1) < 0:
            wn -= 1
    return wn


def perimeter_m(ring):
    points = _closed(ring)
    total = 0.0
    for i, (lon1, lat1) in enumerate([(p[0], p[1]) for p in points]):
        lon2, lat2 = points[(i + 1) % len(points)]
        dlat = math.radians(lat2 - lat1)
        dlon = math.radians(lon2 - lon1)
        a = (
            math.sin(dlat / 2) ** 2
            + math.cos(math.radians(lat1)) * math.cos(math.radians(lat2)) * math.sin(dlon / 2) ** 2
        )
        total += 2 * EARTH_RADIUS_M * math.asin(min(1.0, math.sqrt(a)))
    return total


def spherical_area(ring):
    """Chamberlain-Duquette spherical excess area for (lon, lat) rings."""
    points = _closed(ring)
    if len(points) < 3:
        return 0.0
    total = 0.0
    for i, (lon1, lat1) in enumerate(points):
        lon2, lat2 = points[(i + 1) % len(points)]
        total += math.radians(lon2 - lon1) * (
            2 + math.sin(math.radians(lat1)) + math.sin(math.radians(lat2))
        )
    return abs(total * EARTH_RADIUS_M**2 / 2)
