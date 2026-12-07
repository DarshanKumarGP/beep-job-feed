# Fresher job feed

**Beep engineering task · Frontend track**

Browse fictional roles that accept candidates with zero or one year of experience. The mobile-first page lets you filter by city and role title. Listings are shown newest first. [Live job feed](https://darshankumargp.github.io/beep-job-feed/)

## Run locally

Run the commands from the repository root. The site build and local API use the Python standard library. The tests require pytest.

### Preview the frontend

```console
python -m jobfeed.build_site
python -m http.server 8080 --bind 127.0.0.1 --directory dist
```

Open `http://127.0.0.1:8080/`. The build uses the cleaned feed from `data/jobs.json` and writes the static site to `dist/`. GitHub Actions builds and deploys that directory to GitHub Pages.

### Run the supplied tests

```console
python -m pip install pytest
pytest -q
```

### Run the search API

```console
python -m jobfeed.api --port 8000
```

Open `http://127.0.0.1:8000/jobs?city=Pune&q=analyst`. The API returns a JSON array of fresher roles, newest first. Both filters are optional. `city` matches a normalized city name, and `q` matches a case-insensitive substring of the title.

See the changes and deployment scope in the [submission notes](NOTES.md).
