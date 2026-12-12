# Leonida Field Guide

An unofficial, editable GTA VI fan map for desktop and phone browsers. Browse
1,132 reference pins and 24 mission and discovery notes. Search by category,
filter chapter spoilers, and save your own discoveries with a video link,
timestamp, and location confidence.

## Use it

Download `index.html` and open it in a desktop browser. The core map works
offline; opening source links needs an internet connection. For a phone, serve
the file over HTTP on a trusted local network or use a static HTTPS host. Repo
visibility alone does not host the map.

Your personal pins, finds and favourites stay in your browser, with no account
or cloud sync. Use **Export progress** and **Import progress** to move them
between devices. Keep backup JSON private unless you intend to share it.

## Source files

- `atlas.template.html`: app HTML, styles, and JavaScript, including mobile controls.
- `locations.json`: editable reference points and per-record source attribution.
- `leonida-basemap.png`: attributed map background.
- `coverage.csv`: v1 category coverage audit; not a complete game checklist.
- `build.py`: run `python3 build.py` to regenerate the standalone `index.html`.

The original app code is available under the [MIT License](LICENSE). Map and
location data use separate terms documented in [Third-party notices](THIRD_PARTY_NOTICES.md).
