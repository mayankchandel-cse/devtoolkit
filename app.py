"""DevToolkit API — Flask app (local dev / Render / any WSGI host).

Run locally:
    pip install -r requirements.txt
    python app.py
    # -> http://127.0.0.1:5000/v1

Try it (demo key):
    curl "http://127.0.0.1:5000/v1/quotes/random?api_key=demo"
    curl "http://127.0.0.1:5000/v1/tools/password?length=20&api_key=demo"
"""
import os

from flask import Flask, jsonify, request

import core

app = Flask(__name__)


@app.route("/", methods=["GET"])
def root():
    body, status = core.handle("GET", "/v1")
    return jsonify(body), status


@app.route("/v1", methods=["GET"])
@app.route("/v1/", methods=["GET"])
@app.route("/v1/health", methods=["GET"])
def public():
    body, status = core.handle(request.method, request.path)
    return jsonify(body), status


@app.route("/v1/<path:subpath>", methods=["GET", "POST"])
def api(subpath):
    path = "/v1/" + subpath
    params = dict(request.args)
    headers = {k.lower(): v for k, v in request.headers.items()}
    body = request.get_json(silent=True)
    result, status = core.handle(request.method, path, params=params, body=body,
                                 headers=headers)
    return jsonify(result), status


@app.errorhandler(404)
def not_found(_e):
    body, status = core.err("NOT_FOUND", "Unknown endpoint. See GET /v1 for the list.", 404)
    return jsonify(body), status


@app.errorhandler(405)
def method_not_allowed(_e):
    body, status = core.err("METHOD_NOT_ALLOWED", "Method not allowed on this endpoint.", 405)
    return jsonify(body), status


if __name__ == "__main__":
    port = int(os.environ.get("PORT", "5000"))
    app.run(host="0.0.0.0", port=port)
