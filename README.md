# Fresher job feed

The Python feed cleans 325 fictional posts from `data/jobs.json`. The HTTP API and static site use the same cleaned data and newest-first order.

[Open the live fresher job feed](https://darshankumargp.github.io/beep-job-feed/).

## Run the starter tests

From the folder that contains `pytest.ini`:

```console
python -m pip install pytest
pytest -q
```

## Run the search API

```console
python -m jobfeed.api --port 8000
```

Open `http://127.0.0.1:8000/jobs?city=Pune&q=analyst`. Both query parameters are optional. `city` matches a normalized city name and `q` matches a case-insensitive substring of the job title. The response is a JSON array of fresher roles, newest first.

Python callers can also use `search(jobs, fresher_only=False)` to include jobs with other experience requirements. The API and frontend require only Python's standard library to run or build.

## Preview the mobile-first feed

```console
python -m jobfeed.build_site
python -m http.server 8080 --bind 127.0.0.1 --directory dist
```

Open `http://127.0.0.1:8080/`. The build reads `data/jobs.json` and writes the cleaned listing data alongside the site assets in `dist/`. The browser filters that data by city and role title.

The included GitHub Actions workflow builds `dist/` and publishes it when GitHub Pages uses **GitHub Actions** as its source. GitHub Pages serves the static frontend. Run `jobfeed.api` separately to use the Python endpoint.

See [NOTES.md](NOTES.md) for the assignment notes and [WORK_LOG.md](WORK_LOG.md) for the implementation and verification details.
