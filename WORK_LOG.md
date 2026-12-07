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

## 5. Verify the tests, API and static build

- `pytest -q` passed all three supplied tests. The local AnyIO pytest plugin emitted one deprecation warning. SHA-256 hashes confirmed that `tests/test_feed.py` and `data/jobs.json` stayed byte-for-byte identical.
- Verified the API over HTTP. The unfiltered request returned 164 fresher roles newest first. `GET /jobs?city=Pune&q=analyst` returned one Data Analyst role. Mixed case and URL-encoded spaces produced the same match. An unmatched query returned an empty JSON array. Also checked HTTP 404 and 405 responses.
- Checked the Python search directly for a city alias, the `fresher_only=False` option, and preservation of the input records. Verified the generated `dist/jobs.json` matches the Python search output and checked the JavaScript syntax with Node.js.

## 6. Publish and verify the live page

- Pushed the source to a public repository. The first deployment ran before Pages was enabled. Set **GitHub Actions** as the Pages source and reran successfully. [Public repository](https://github.com/DarshanKumarGP/beep-job-feed)
- Opened the live feed in a browser and checked a 390 px mobile viewport and a 1280 px desktop viewport. Confirmed one and two card columns respectively. Checked the combined Pune and analyst filters, empty results, clear filters and loading the next 12 roles. [Live frontend](https://darshankumargp.github.io/beep-job-feed/)
- The brief asks the applicant to select one track. This repository implements both at the applicant's request. GitHub Pages hosts the frontend, and the Python API runs locally. Beep's hidden tests are run by the reviewer.
