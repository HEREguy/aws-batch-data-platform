"""Tests for converting USGS GeoJSON features into earthquake events."""

import json
from datetime import UTC, datetime
from pathlib import Path

import pytest

from airflow_elt_project.usgs_earthquake import EarthquakeEvent, parse_earthquake_response

FIXTURE_PATH = Path(__file__).parents[1] / "fixtures" / "usgs_earthquake_response.json"


@pytest.fixture
def usgs_earthquake_response() -> dict[str, object]:
    """Load one representative USGS GeoJSON response."""
    response = json.loads(FIXTURE_PATH.read_text(encoding="utf-8"))
    assert isinstance(response, dict)
    features = response["features"]
    assert isinstance(features, list)
    feature = features[0]
    assert isinstance(feature, dict)
    return response


def test_parse_earthquake_response_maps_fields_and_converts_timestamps(
    usgs_earthquake_response: dict[str, object],
) -> None:
    events = parse_earthquake_response(usgs_earthquake_response)

    assert events == [
        EarthquakeEvent(
            event_id="aka2026xzusxu",
            magnitude=1.5,
            place="21 km ENE of Minto, Alaska",
            event_time=datetime(2026, 12, 4, 17, 40, 21, 806000, tzinfo=UTC),
            updated_at=datetime(2026, 12, 4, 17, 41, 54, 184000, tzinfo=UTC),
            longitude=-148.947,
            latitude=65.24,
            depth_km=3.8,
        )
    ]


def test_parse_earthquake_response_allows_nullable_fields(
    usgs_earthquake_response: dict[str, object],
) -> None:
    features = usgs_earthquake_response["features"]
    assert isinstance(features, list)
    feature = features[0]
    assert isinstance(feature, dict)
    properties = feature["properties"]
    geometry = feature["geometry"]
    assert isinstance(properties, dict)
    assert isinstance(geometry, dict)
    properties["mag"] = None
    properties["place"] = None
    geometry["coordinates"] = [-148.947, 65.24]

    event = parse_earthquake_response(usgs_earthquake_response)[0]

    assert event.magnitude is None
    assert event.place is None
    assert event.depth_km is None


def test_parse_earthquake_response_rejects_invalid_timestamp(
    usgs_earthquake_response: dict[str, object],
) -> None:
    features = usgs_earthquake_response["features"]
    assert isinstance(features, list)
    feature = features[0]
    assert isinstance(feature, dict)
    properties = feature["properties"]
    assert isinstance(properties, dict)
    properties["time"] = "not-a-timestamp"

    with pytest.raises(ValueError, match="properties.time"):
        parse_earthquake_response(usgs_earthquake_response)
