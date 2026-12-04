"""Parsing helpers and data model for USGS earthquake events."""

from collections.abc import Mapping
from dataclasses import dataclass
from datetime import UTC, datetime, timedelta
from math import isfinite
from typing import cast


@dataclass(frozen=True)
class EarthquakeEvent:
    """Curated fields for one USGS earthquake event."""

    event_id: str
    magnitude: float | None
    place: str | None
    event_time: datetime
    updated_at: datetime
    longitude: float
    latitude: float
    depth_km: float | None


def parse_earthquake_response(response: Mapping[str, object]) -> list[EarthquakeEvent]:
    """Parse a USGS GeoJSON FeatureCollection into curated earthquake events."""
    collection = _as_mapping(response, "response")
    if collection.get("type") != "FeatureCollection":
        raise ValueError("response.type must be 'FeatureCollection'")

    features = collection.get("features")
    if not isinstance(features, list):
        raise ValueError("response.features must be a list")

    return [
        _parse_earthquake_feature(_as_mapping(feature, f"response.features[{index}]"), index)
        for index, feature in enumerate(features)
    ]


def _parse_earthquake_feature(
    feature: Mapping[str, object],
    index: int,
) -> EarthquakeEvent:
    path = f"response.features[{index}]"
    if feature.get("type") != "Feature":
        raise ValueError(f"{path}.type must be 'Feature'")

    properties = _as_mapping(feature.get("properties"), f"{path}.properties")
    geometry = _as_mapping(feature.get("geometry"), f"{path}.geometry")
    if geometry.get("type") != "Point":
        raise ValueError(f"{path}.geometry.type must be 'Point'")

    coordinates = geometry.get("coordinates")
    if not isinstance(coordinates, list) or len(coordinates) < 2:
        raise ValueError(f"{path}.geometry.coordinates must contain longitude and latitude")

    longitude = _required_float(coordinates[0], f"{path}.geometry.coordinates[0]")
    latitude = _required_float(coordinates[1], f"{path}.geometry.coordinates[1]")
    if not -180 <= longitude <= 180:
        raise ValueError(f"{path}.geometry.coordinates[0] must be between -180 and 180")
    if not -90 <= latitude <= 90:
        raise ValueError(f"{path}.geometry.coordinates[1] must be between -90 and 90")

    return EarthquakeEvent(
        event_id=_required_string(feature.get("id"), f"{path}.id"),
        magnitude=_optional_float(properties.get("mag"), f"{path}.properties.mag"),
        place=_optional_string(properties.get("place"), f"{path}.properties.place"),
        event_time=_timestamp_from_epoch_milliseconds(
            properties.get("time"), f"{path}.properties.time"
        ),
        updated_at=_timestamp_from_epoch_milliseconds(
            properties.get("updated"), f"{path}.properties.updated"
        ),
        longitude=longitude,
        latitude=latitude,
        depth_km=(
            _optional_float(coordinates[2], f"{path}.geometry.coordinates[2]")
            if len(coordinates) > 2
            else None
        ),
    )


def _as_mapping(value: object, path: str) -> Mapping[str, object]:
    if not isinstance(value, Mapping) or not all(isinstance(key, str) for key in value):
        raise ValueError(f"{path} must be an object with string keys")
    return cast(Mapping[str, object], value)


def _required_string(value: object, path: str) -> str:
    if not isinstance(value, str) or not value:
        raise ValueError(f"{path} must be a non-empty string")
    return value


def _optional_string(value: object, path: str) -> str | None:
    if value is None:
        return None
    if not isinstance(value, str):
        raise ValueError(f"{path} must be a string or null")
    return value


def _required_float(value: object, path: str) -> float:
    number = _optional_float(value, path)
    if number is None:
        raise ValueError(f"{path} must be a number")
    return number


def _optional_float(value: object, path: str) -> float | None:
    if value is None:
        return None
    if isinstance(value, bool) or not isinstance(value, int | float):
        raise ValueError(f"{path} must be a number or null")

    number = float(value)
    if not isfinite(number):
        raise ValueError(f"{path} must be finite")
    return number


def _timestamp_from_epoch_milliseconds(value: object, path: str) -> datetime:
    if isinstance(value, bool) or not isinstance(value, int):
        raise ValueError(f"{path} must be an integer Unix timestamp in milliseconds")

    seconds, milliseconds = divmod(value, 1000)
    try:
        return datetime.fromtimestamp(seconds, tz=UTC) + timedelta(milliseconds=milliseconds)
    except (OverflowError, OSError, ValueError) as error:
        raise ValueError(f"{path} is outside the supported datetime range") from error
