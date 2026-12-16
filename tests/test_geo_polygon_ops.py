import json

from geo_polygon_ops import (
    centroid,
    orientation,
    point_in_polygon,
    signed_area,
    spherical_area,
    winding_number,
)
from geo_polygon_ops.cli import main

SQUARE = [(0, 0), (10, 0), (10, 10), (0, 10)]
SQUARE_CW = [(0, 0), (0, 10), (10, 10), (10, 0)]


def test_containment_and_winding():
    assert point_in_polygon((5, 5), SQUARE) is True
    assert point_in_polygon((15, 5), SQUARE) is False
    assert point_in_polygon((0, 5), SQUARE) is True  # boundary counts inside
    assert winding_number((5, 5), SQUARE) == 1
    assert winding_number((5, 5), SQUARE_CW) == -1
    assert winding_number((20, 20), SQUARE) == 0


def test_area_orientation_centroid():
    assert signed_area(SQUARE) == 100.0
    assert signed_area(SQUARE_CW) == -100.0
    assert orientation(SQUARE) == "counter-clockwise"
    assert centroid(SQUARE) == (5.0, 5.0)
    # 1x1 degree cell at equator ~ 12364 km^2
    area = spherical_area([(0, 0), (1, 0), (1, 1), (0, 1)])
    assert 1.2e10 < area < 1.3e10


def test_cli(capsys):
    assert main(["contains", "5,5", "--polygon", "0,0;10,0;10,10;0,10", "--json"]) == 0
    assert json.loads(capsys.readouterr().out)["inside"] is True
