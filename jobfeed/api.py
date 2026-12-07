"""Serve the starter job data over HTTP using the Python standard library."""

import argparse
import json
from http import HTTPStatus
from pathlib import Path
from urllib.parse import parse_qs
from wsgiref.simple_server import make_server

from .feed import load, search

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "jobs.json"


def create_app(jobs):
    """Build a WSGI application for a collection of job records."""

    def app(environ, start_response):
        headers = [("Content-Type", "application/json; charset=utf-8")]
        if environ["PATH_INFO"] != "/jobs":
            status = HTTPStatus.NOT_FOUND
            payload = {"error": "Not found"}
        elif environ["REQUEST_METHOD"] != "GET":
            status = HTTPStatus.METHOD_NOT_ALLOWED
            headers.append(("Allow", "GET"))
            payload = {"error": "Method not allowed"}
        else:
            query = parse_qs(environ["QUERY_STRING"])
            status = HTTPStatus.OK
            payload = search(
                jobs,
                city=query.get("city", [None])[0],
                role_contains=query.get("q", [None])[0],
            )

        body = json.dumps(payload, ensure_ascii=False).encode("utf-8")
        headers.append(("Content-Length", str(len(body))))
        start_response(f"{status.value} {status.phrase}", headers)
        return [body]

    return app


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--host", default="127.0.0.1")
    parser.add_argument("--port", default=8000, type=int)
    args = parser.parse_args()

    with make_server(args.host, args.port, create_app(load(DATA_PATH))) as server:
        print(f"Job feed API listening at http://{args.host}:{server.server_port}", flush=True)
        server.serve_forever()


if __name__ == "__main__":
    main()
