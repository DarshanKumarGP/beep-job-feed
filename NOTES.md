# Submission notes

- `pytest -q` could not import `jobfeed`. Added the repository root to pytest's import path.
- City aliases were case-sensitive. Normalized case and whitespace before lookup.
- Discarded the upper-bound experience check and raw duplicate keys. The feed now uses the lowest experience value and keeps the first match by normalized company, title and city.
- Built and deployed a mobile-first feed with city and role filters using the cleaned starter data.
- Split the Pages workflow into build and deploy jobs after a deployment could not find the newly uploaded artifact.
- Added `GET /jobs` for local use. GitHub Pages hosts the static frontend.
- All three supplied tests passed. Beep runs its hidden tests separately.
