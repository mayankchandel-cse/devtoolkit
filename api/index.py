"""DevToolkit API — Vercel serverless entrypoint.

Deploy (one-time, needs a Vercel login in the browser):
    npm i -g vercel
    vercel login
    vercel --prod
The Flask app below is picked up automatically by Vercel's Python runtime.
"""
from app import app  # noqa: F401  (Vercel serves the `app` object)
