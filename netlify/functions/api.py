"""DevToolkit API — Netlify serverless function (Python).

Deploy (one-time, needs a Netlify login in the browser):
    npm i -g netlify-cli
    netlify login
    netlify deploy --prod
netlify.toml already points at this folder.
"""
import json
import sys
import os

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

import core


def handler(event, context):
    method = event.get("httpMethod", "GET")
    path = event.get("path", "/")
    # Netlify passes the full request path, e.g.
    # /.netlify/functions/api/v1/quotes/random — core.handle routes on
    # the /v1/... path only, so strip the function prefix first.
    prefix = "/.netlify/functions/api"
    if path.startswith(prefix):
        path = path[len(prefix):] or "/"
    params = event.get("queryStringParameters") or {}
    headers = {k.lower(): v for k, v in (event.get("headers") or {}).items()}
    body = None
    raw = event.get("body")
    if raw:
        try:
            body = json.loads(raw)
        except ValueError:
            body = None
    result, status = core.handle(method, path, params=params, body=body, headers=headers)
    return {
        "statusCode": status,
        "headers": {"Content-Type": "application/json"},
        "body": json.dumps(result),
    }
