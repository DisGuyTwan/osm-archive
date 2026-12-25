# osm-archive

OpenStreetMap features for Quebec and Ontario (buildings, streets, ponds and
lakes, golf courses and what's on them), packed in small tiles so a server can read only the few
under a property. Used by the calculator at https://calculator.antoinesimard.com.

A GitHub Action rebuilds it every night from
[Geofabrik's extracts](https://download.geofabrik.de/north-america/canada.html)
and publishes it on the
[`osm-data` release](https://github.com/DisGuyTwan/osm-archive/releases/tag/osm-data):
`osm-YYYYMMDD.bin` (the two newest builds) and `latest.json`, which names the
current one. The file format is described at the top of `build.py`.

- `build.sh`, `build.py`: cut the extracts down and pack them (osmium-tool,
  pyosmium, shapely)
- `check.py`: looks a few lakes up in the build before it's published
- `fixture/`: a tiny source and its archive. The calculator tests its reader on
  a copy of `fixture.bin`, so change the format in both places together.

This repository has to stay public: the app reads the release without a login.

Data © [OpenStreetMap contributors](https://www.openstreetmap.org/copyright),
under the [Open Database License](https://opendatacommons.org/licenses/odbl/1-0/).
