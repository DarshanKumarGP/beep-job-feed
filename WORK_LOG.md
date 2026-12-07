# Work log

## 1. Reproduce the failures

Ran `pytest -q` from the inner `job-feed-starter` folder. It failed at collection because the console entry point could not import the local `jobfeed` package. Ran `python -m pytest -q` from the same folder and reproduced the three assertion failures for city aliases, minimum experience and duplicates. Added `pytest.ini` so the original `pytest -q` command can import the package.

## 2. Fix the feed in `jobfeed/feed.py`

| Function | Change |
| --- | --- |
| `load` | Read JSON as UTF-8. The existing default path and explicit path argument still work. |
| `normalize_city` | Collapse whitespace and look up aliases case-insensitively. Unmapped names keep the title-case fallback. |
| `min_years` | Convert the numbers to integers and select the minimum. Fresher and internship text still yields zero. Text without a recognized value still yields `None`. |
| `is_fresher` | The existing zero-or-one-year rule now uses the corrected minimum. |
| `dedupe` | Compare normalized company, title and city, including city aliases. Keep the first record for each key. URL tracking parameters are outside that key. |
| `fresher_feed` | The existing feed now uses the corrected deduplication, experience parser and city normalization. |

## 3. Add search and HTTP

- `search` in `jobfeed/feed.py` normalizes the city query, matches a role-title substring case-insensitively, and filters freshers by default. `fresher_only=False` includes other experience levels. Results are sorted by `posted_on`, newest first.
- `create_app` in `jobfeed/api.py` reads `city` and `q` from `GET /jobs` and serializes the search results as JSON. Unknown routes return 404 and other methods on `/jobs` return 405.
- `main` in `jobfeed/api.py` loads `data/jobs.json` relative to the source file and starts a local standard-library WSGI server.

## 4. Build the mobile-first page

- `main` in `jobfeed/build_site.py` runs the Python search on the starter data, copies `web/` to `dist/`, and writes the cleaned feed as `dist/jobs.json`.
- `web/index.html` lays out the labeled search and city controls, status and job list. `web/styles.css` starts with one column and adds a second column on wider screens.
- In `web/app.js`, `applyFilters` combines the city and title filters and resets the visible results. `appendJobs` renders up to 12 cards at a time, updates the displayed count, and supports loading more. The module also handles clear, empty results and data-loading errors.
- `.github/workflows/pages.yml` builds the static files and deploys them through GitHub Pages. `.gitignore` excludes the generated site and local Python caches.

## 5. Verify and record limits

`pytest -q` passed all three supplied tests. Compared SHA-256 hashes of `tests/test_feed.py` and `data/jobs.json` before and after the edits to confirm both files stayed byte-for-byte identical. The starter instructions describe two alternative tracks. This implementation includes both at the applicant's request. Beep's hidden tests are run by the reviewer.
