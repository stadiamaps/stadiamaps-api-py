import json
from pathlib import Path

from stadiamaps import (
    Contour,
    Coordinate,
    IsochroneRequest,
    MapMatch200Response,
    MatrixResponse,
    OsrmMapMatchResponse,
    RouteSummary,
)


def test_reverse_isochrone_request_serializes_reverse():
    request = IsochroneRequest(
        locations=[Coordinate(lat=59.437, lon=24.744)],
        costing="pedestrian",
        contours=[Contour(time=5)],
        reverse=True,
    )

    assert request.to_dict()["reverse"] is True


def test_matrix_response_decodes_named_waypoints_and_cost():
    fixture = Path(__file__).with_name("fixtures") / "named-matrix.json"
    response = MatrixResponse.from_json(fixture.read_text())

    assert response.sources[0].name == "from"
    assert response.targets[0].name == "to"
    assert response.sources_to_targets[0][0].cost == 202.205
    assert json.loads(response.to_json()) == json.loads(fixture.read_text())


def test_route_summary_preserves_shape_index_and_floor_level():
    summary = RouteSummary(
        time=0,
        length=0,
        min_lat=59.437,
        max_lat=59.437,
        min_lon=24.744,
        max_lon=24.744,
        cost=0,
        has_time_restrictions=False,
        has_toll=False,
        has_highway=False,
        has_ferry=False,
        level_changes=[[0, -0.5]],
    )

    assert summary.level_changes[0][0] == 0
    assert summary.level_changes[0][1] == -0.5
    assert json.loads(summary.to_json())["level_changes"] == [[0, -0.5]]


def test_osrm_map_match_preserves_unmatched_tracepoints():
    fixture = Path(__file__).with_name("fixtures") / "osrm-map-match.json"
    raw = fixture.read_text()
    wrapper = MapMatch200Response.from_json(raw)
    response = wrapper.actual_instance

    assert isinstance(response, OsrmMapMatchResponse)
    assert response.matchings[0].confidence == 1.0
    assert response.tracepoints[0].location == [24.743996, 59.43701]
    assert response.tracepoints[1] is None
    assert json.loads(wrapper.to_json())["tracepoints"] == json.loads(raw)["tracepoints"]
