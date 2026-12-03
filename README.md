# DevToolkit API

A multi-tool utility API for developers: programming/motivational quotes, jokes,
tech facts, password & UUID generators, hashing, Base64, lorem ipsum, slug/case
converters, colour conversion, text analysis and random test data.

Built for Mayank Chandel (GitHub: mayankchandel-cse) to list on RapidAPI.
Python 3 + Flask. No database, no paid services, no external API keys needed.

## Files

| File | Purpose |
| --- | --- |
| `core.py` | All logic + datasets (framework-free, pure stdlib) |
| `app.py` | Flask app — local dev, Render, any WSGI host |
| `api/index.py` | Vercel serverless entrypoint (Flask) |
| `netlify/functions/api.py` | Netlify serverless function |
| `vercel.json`, `netlify.toml` | Deploy config for Vercel / Netlify |
| `requirements.txt` | `flask==3.1.0` |
| `openapi.yaml` | OpenAPI 3 spec — import into RapidAPI when creating the listing |
| `rapidapi-listing.md` | Listing title, description, pricing tiers, deploy steps |

## Run locally

```bash
python3 -m venv .venv
.venv/bin/pip install -r requirements.txt
PORT=5001 .venv/bin/python app.py
# -> http://127.0.0.1:5001/v1
```

## Authentication

- Send `X-API-Key` header or `?api_key=...`.
- Demo key: `demo` (works for trying every endpoint).
- Requests arriving through the RapidAPI gateway (with `X-RapidAPI-Key`) are
  accepted without a separate key — RapidAPI handles auth and billing.

## Endpoints (19)

Base path: `/v1` — every response is JSON: `{"success": true, "data": ...}`
or `{"success": false, "error": {"code": ..., "message": ...}}`.

| Method | Endpoint | What it does |
| --- | --- | --- |
| GET | `/v1` | API index + endpoint list (no key needed) |
| GET | `/v1/health` | `{"status": "ok"}` (no key needed) |
| GET | `/v1/quotes/random?category=programming\|motivation\|general` | One random quote (36 in dataset) |
| GET | `/v1/quotes?category=&limit=5` | Up to 20 quotes |
| GET | `/v1/jokes/random?category=programming\|general` | One random joke (30 in dataset) |
| GET | `/v1/jokes?limit=5` | Up to 20 jokes |
| GET | `/v1/facts/random` | One random tech fact (24 in dataset) |
| GET | `/v1/facts?limit=5` | Up to 20 facts |
| GET | `/v1/tools/password?length=16&uppercase=true&digits=true&symbols=true` | Secure random password (4–128 chars) |
| GET | `/v1/tools/uuid?count=1` | UUID v4 (up to 20) |
| GET | `/v1/tools/hash?text=hello&algorithm=sha256` | md5 / sha1 / sha256 / sha512 |
| GET | `/v1/tools/base64?action=encode\|decode&text=...` | Base64 encode / decode |
| GET | `/v1/tools/lorem?paragraphs=2` | Lorem ipsum paragraphs (or `?words=50`) |
| GET | `/v1/tools/slugify?text=Hello World` | URL slug |
| GET | `/v1/tools/case?text=hello world&style=camel\|pascal\|snake\|kebab\|upper\|lower\|title\|constant` | Case conversion |
| GET | `/v1/tools/color?hex=FF5733` or `?rgb=255,87,51` | HEX ↔ RGB ↔ HSL |
| GET | `/v1/tools/random-user?count=1` | Fake user (name, username, email, phone, city, address) |
| GET | `/v1/tools/random-number?min=1&max=100&count=3` | Random integers |
| GET | `/v1/tools/dice?sides=6&count=2` | Dice rolls + total |
| GET | `/v1/tools/coinflip` | heads / tails |
| POST | `/v1/tools/text/analyze` `{"text": "..."}` | Words, chars, sentences, reading time, Flesch score, sentiment |

## Example calls

```bash
curl "http://127.0.0.1:5001/v1/quotes/random?api_key=demo"
curl "http://127.0.0.1:5001/v1/tools/password?length=20&api_key=demo"
curl "http://127.0.0.1:5001/v1/tools/hash?text=hello&algorithm=sha256&api_key=demo"
curl -X POST "http://127.0.0.1:5001/v1/tools/text/analyze?api_key=demo" \
  -H "Content-Type: application/json" \
  -d '{"text":"I love building great software!"}'
```

## Deploy (free tier, no card)

### Vercel (recommended)
```bash
npm i -g vercel
vercel login        # one-time, in the browser
vercel --prod
```
`api/index.py` + `vercel.json` are already set up. Base URL will be
`https://<project>.vercel.app` — use that as the RapidAPI base URL.

### Netlify
```bash
npm i -g netlify-cli
netlify login       # one-time, in the browser
netlify deploy --prod
```
`netlify.toml` + `netlify/functions/api.py` are already set up.

### Render (free tier)
Create a free Web Service from the repo, build `pip install -r requirements.txt`,
start `python app.py`. (Render's free tier sleeps after inactivity.)

## Pricing on RapidAPI (set when listing — all below market)

| Plan | Price | Requests/month |
| --- | --- | --- |
| BASIC | Free | 500 |
| PRO | $5/mo | 10,000 |
| ULTRA | $12/mo | 100,000 |
| MEGA | $29/mo | 500,000 |

RapidAPI keeps a 25% commission and pays providers via PayPal only.
Typical competitors: API Ninjas $39/mo, API League from $7/mo, most RapidAPI
utility PRO tiers $9.99–$19.99/mo — so $5/mo undercuts the market.

## Verified locally (29 Nov 2026)

All 19 endpoints tested with curl on port 5001: correct JSON everywhere,
401 for missing/wrong key, 400 for missing/invalid params, 404 for unknown
routes, and RapidAPI gateway headers (`X-RapidAPI-Key`) accepted.
SHA-256 of "hello" verified: `2cf24dba5fb0a30e26e83b2ac5b9e29e1b161e5c1fa7425e73043362938b9824`.
Base64 of "hello world" verified: `aGVsbG8gd29ybGQ=`.
