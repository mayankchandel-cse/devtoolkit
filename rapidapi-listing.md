# RapidAPI listing — DevToolkit API (ready to paste)

Status (29 Nov 2026): API built and verified locally. **NOT yet deployed to a
public URL and NOT yet listed on RapidAPI** — both remaining steps need a
browser sign-in, which this subagent cannot do. Everything below is ready to
copy-paste; no step needs payment (if any step asks for a card, DROP it per
Mayank's 29 Nov 2026 rule).

## Listing copy

- **Name:** DevToolkit API
- **Short description:** Quotes, jokes, tech facts, text tools and random test
  data for developers — 19 endpoints behind one key.
- **Long description:** DevToolkit API packs the utilities developers reach for
  every day into a single fast, stateless API: programming and motivational
  quotes, jokes, tech facts, secure password and UUID generators, hashing
  (MD5/SHA-1/SHA-256/SHA-512), Base64, lorem ipsum, slug and case converters,
  colour conversion (HEX/RGB/HSL), text analysis (word count, reading time,
  Flesch score, sentiment) and random test data (users, numbers, dice,
  coin flips). No database, no external dependencies — responses in
  milliseconds. Ideal for side projects, prototypes, test data, and apps that
  need content or tools without another SDK.
- **Category:** Tools / Utilities (also fits: Data, Text Analysis)
- **Tags:** quotes, jokes, facts, password generator, uuid, hash, base64,
  lorem ipsum, text analysis, random data, developer tools, utilities
- **Website:** https://github.com/mayankchandel-cse
- **OpenAPI spec:** `openapi.yaml` in this folder (import it when creating the
  API on RapidAPI; replace `REPLACE-WITH-DEPLOYED-BASE-URL` with the live
  base URL first).

## Pricing (below market — set exactly like this)

| Plan | Price | Requests / month | Notes |
| --- | --- | --- | --- |
| BASIC | Free | 500 | Generous free tier to attract subscribers |
| PRO | $5 / month | 10,000 | Undercuts API League ($7/mo) and typical RapidAPI PRO tiers ($9.99–$19.99) |
| ULTRA | $12 / month | 100,000 | Undercuts API Ninjas ($39/mo for 100k calls) |
| MEGA | $29 / month | 500,000 | For heavy users |

- RapidAPI takes a 25% commission (provider keeps 75%).
- RapidAPI pays providers **via PayPal only** — Mayank will need a free
  PayPal account to receive payouts (creating one is free; no card needed
  to create it). If PayPal ever asks for a card/bank, that step is his call.
- Overages: leave at default or $0.001 per extra call on PRO and above.

## Step 1 — Deploy (free, no card) — needs one browser login

Pick one (Vercel recommended; code for both is already in this folder):

**Vercel**
1. `npm i -g vercel`
2. `vercel login` (Google sign-in with chandelmayank71@gmail.com, in the browser)
3. From `~/workspace/rapidapi`: `vercel --prod`
4. Note the URL, e.g. `https://devtoolkit-api.vercel.app`

**Netlify** (Mayank already has an account — Google sign-in 29 Nov)
1. `npm i -g netlify-cli`
2. `netlify login`
3. From `~/workspace/rapidapi`: `netlify deploy --prod`
4. Note the URL, e.g. `https://devtoolkit-api.netlify.app`

Then verify: `curl "https://<url>/v1/quotes/random?api_key=demo"` must return JSON.

## Step 2 — List on RapidAPI (free) — needs the browser

1. Go to https://rapidapi.com/provider (sign in with Google —
   chandelmayank71@gmail.com) and click **Add New API**.
2. Fill in the listing copy above; set the base URL to the deployed URL.
3. Import `openapi.yaml` (after replacing the placeholder base URL) so all
   19 endpoints appear with docs.
4. Create the four pricing plans exactly as in the table above.
5. Publish. No payment is needed to list an API. **If RapidAPI asks for a
   credit card at any point, STOP — per Mayank's rule that part is dropped.**

## Market research summary (29 Nov 2026)

- RapidAPI Hub: 40,000–98,000+ APIs, 4M+ developers; provider revenue share
  75/25 in the provider's favour; payouts via PayPal only.
- Highest-subscriber categories: Data & Analytics, Text & NLP, Image & Video,
  Social Media, SEO & Marketing, Finance, Travel, Health & Food, Location &
  Maps, Productivity Tools (QR codes, PDF tools, URL shortener, barcode).
- Generic quotes/jokes/weather/currency APIs are saturated and mostly free
  (e.g. JokeAPI is unrestricted; API Ninjas gives 3,000 calls/month free) —
  so this API competes as a **bundle** (19 tools, one key) at below-market
  prices instead of as a single generic feed.
- Realistic earnings benchmarks for solo developers: niche data APIs
  $200–$800/month median, utility APIs $500–$2,000/month with higher
  subscriber counts at lower prices. New APIs start invisible (discovery
  rewards subscriber count), so early earnings are likely $0 until the free
  tier attracts users. No usage or revenue numbers are claimed anywhere —
  nothing is invented.
- Competitor prices checked: API Ninjas $39/mo (100k calls, 3,000/mo free),
  API League from $7/mo (50 tokens/day free), typical RapidAPI PRO tiers
  $9.99–$19.99/mo. Our $5/mo PRO and $12/mo ULTRA undercut all of them.
- Build cost: zero. Python/Flask, no database, no external keys, stateless —
  runs on any free tier.

## What still needs Mayank (nothing needs payment)

1. One-time Vercel or Netlify login in his own browser to deploy (free tier,
   no card). Cannot be done by an agent without browser sign-in.
2. RapidAPI provider listing in the browser (free; copy-paste from this file).
3. A free PayPal account later, only when payouts start (no card needed to
   create it).
