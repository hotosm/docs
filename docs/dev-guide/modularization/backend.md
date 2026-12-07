# Backend Python Modules

## [OSM Login Python](https://hotosm.github.io/osm-login-python)

A way to consistently implement OSM login (via underlying OAuth2) in
our applications.

## [Drone Flightplan](https://github.com/hotosm/drone-flightplan)

A module within DroneTM that can generate flightplans for various
drone models standalone. Useful for integrating into workflows
outside of DroneTM, such as within QGIS plugins.

## [PG Nearest City](https://hotosm.github.io/pg-nearest-city)

A very simple tool for reverse-geocoding points to the nearest
city over 1000 population. Requires no network requests and
runs entirely in an attached PostGIS instance.

## [GeoJSON AOI Parser](https://hotosm.github.io/geojson-aoi-parser)

Consistent parsing of user GeoJSON uploads, for processing by tools
such as raw-data-api, FieldTM, Drone-TM, etc, using an underlying
PostGIS database.

## [Raw Data API Py](https://hotosm.github.io/raw-data-api-py)

A Python wrapper for HOT's raw-data-api. This allows for downloading
of frequently updated OSM data very conveniently.

## [OSM Fieldwork](https://github.com/hotosm/field-tm/tree/dev/src/backend/packages/osm-fieldwork)

Various utility programs useful for field data collection using ODK
Central. These modules are used extensively in FieldTM for all the
backend data processing.

## [Area Splitter](https://github.com/hotosm/field-tm/tree/dev/src/backend/packages/area-splitter)

A splitting algorithm using PostGIS to divide an area into task areas,
factoring in prominent map features (roads, rivers, etc).

The division is configurable via various parameters.

Used by FieldTM and DroneTM.

## [fAIr Utilities](https://github.com/hotosm/fAIr-utilities)

Various machine learning utils used within the fAIr backend.
