# geo-polygon-ops

Point-in-polygon (ray casting), winding number, orientation, planar centroid, perimeter, and spherical area for lat/lon rings. Written in Python for geospatial geometry, spatial indexing, and routing, it runs locally and its test suite is fully testable offline.

## Problem

Containment and area answers drive geofencing and coverage math. This toolkit implements ray casting with boundary handling, signed winding, and Chamberlain–Duquette spherical area.

## Quickstart

1. Install:

```bash
python -m venv .venv && source .venv/bin/activate
pip install -e ".[dev]"
```

2. Point-in-polygon test:

```bash
geo-polygon-ops contains 5,5 --polygon "0,0;10,0;10,10;0,10" --json
```

3. Polygon info:

```bash
geo-polygon-ops info --polygon "0,0;1,0;1,1;0,1" --json
```

## Architecture

Rings accept (x, y) pairs with or without closing point repeated. Signed shoelace area gives orientation; centroid uses the standard polygon formula with vertex-average fallback for degenerate rings.

## Usage

```python
from geo_polygon_ops import point_in_polygon

print(point_in_polygon((5, 5), [(0, 0), (10, 0), (10, 10), (0, 10)]))
```

CLI commands: `contains X,Y --polygon x,y;...` and `info --polygon x,y;...`, each with `--json`.

## License

Apache-2.0. See [LICENSE](LICENSE).
