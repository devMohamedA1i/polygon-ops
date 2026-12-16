"""CLI for geo-polygon-ops."""

from __future__ import annotations

import argparse
import json

from . import __version__
from .core import centroid, orientation, point_in_polygon, signed_area, spherical_area


def build_parser():
    p = argparse.ArgumentParser(
        prog="geo-polygon-ops", description="Polygon containment/area operations."
    )
    sub = p.add_subparsers(dest="command", required=True)
    contains = sub.add_parser("contains", help="point-in-polygon test")
    contains.add_argument("point")
    contains.add_argument("--polygon", required=True, help="semicolon-separated x,y points")
    contains.add_argument("--json", action="store_true")
    info = sub.add_parser("info", help="area/orientation/centroid of a polygon")
    info.add_argument("--polygon", required=True)
    info.add_argument("--json", action="store_true")
    p.add_argument("--version", action="version", version=f"%(prog)s {__version__}")
    return p


def _parse_poly(text):
    ring = []
    for chunk in str(text).split(";"):
        x, _, y = chunk.partition(",")
        ring.append((float(x), float(y)))
    return ring


def main(argv=None):
    args = build_parser().parse_args(argv)
    ring = _parse_poly(args.polygon)
    if args.command == "contains":
        x_text, _, y_text = args.point.partition(",")
        inside = point_in_polygon((float(x_text), float(y_text)), ring)
        result = {"inside": inside}
    else:
        result = {
            "signed_area": signed_area(ring),
            "orientation": orientation(ring),
            "centroid": centroid(ring),
            "spherical_area_m2": spherical_area(ring),
        }
    print(json.dumps(result, indent=2) if args.json else result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
