"""Tiny job feed for freshers. Read data/jobs.json, clean it, and filter it."""

import json
import re

CITY_ALIASES = {
    "bangalore": "Bengaluru",
    "gurgaon": "Gurugram",
    "delhi": "New Delhi",
    "navi mumbai": "Mumbai",
}


def load(path="data/jobs.json"):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def normalize_city(city):
    name = " ".join(city.split())
    return CITY_ALIASES.get(name.casefold(), name.title())


def min_years(experience):
    """Smallest number of years a post accepts. 'Fresher'/'Internship' = 0."""
    text = experience.casefold()
    if "fresher" in text or "intern" in text:
        return 0
    return min(map(int, re.findall(r"\d+", text)), default=None)


def is_fresher(job):
    """A post is for freshers if it accepts 0 or 1 years."""
    y = min_years(job["experience"])
    return y is not None and y <= 1


def dedupe(jobs):
    """Keep the first post for each normalized company, title and city."""
    seen = set()
    unique = []
    for job in jobs:
        key = (
            " ".join(job["company"].split()).casefold(),
            " ".join(job["title"].split()).casefold(),
            normalize_city(job["city"]).casefold(),
        )
        if key not in seen:
            seen.add(key)
            unique.append(job)
    return unique


def fresher_feed(jobs):
    return [
        dict(j, city=normalize_city(j["city"]))
        for j in dedupe(jobs)
        if is_fresher(j)
    ]


def search(jobs, city=None, role_contains=None, fresher_only=True):
    """Return matching jobs, ordered by ISO posting date from newest to oldest."""
    city = normalize_city(city) if city is not None else ""
    role = role_contains.strip().casefold() if role_contains is not None else ""
    feed = fresher_feed(jobs) if fresher_only else (
        dict(job, city=normalize_city(job["city"])) for job in dedupe(jobs)
    )
    matches = [
        job
        for job in feed
        if (not city or job["city"] == city) and role in job["title"].casefold()
    ]
    return sorted(matches, key=lambda job: job.get("posted_on") or "", reverse=True)
