# Notes
The pytest console command could not import the local `jobfeed` package. `pytest.ini` adds the repo root.
City aliases were case-sensitive. City cleanup now folds case and whitespace before lookup.
Experience ranges used the upper number. The parser now takes the lowest numeric requirement.
Deduplication compared raw fields. It now keeps the first match by normalized company, title and city, regardless of URL.
Added case-insensitive search and a newest-first JSON endpoint at `GET /jobs`.
Built a mobile-first filterable feed using data exported by the same Python search.
Kept the supplied tests and dataset. Replaced raw duplicate keys and the upper-bound parser.
The static site runs independently. The Python API is available to run locally.
