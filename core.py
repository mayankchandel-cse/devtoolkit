"""
DevToolkit API — core logic (pure stdlib, no framework dependency).

A multi-tool utility API for developers: quotes, jokes, tech facts,
password/UUID/hash/base64 generators, lorem ipsum, text analysis,
case conversion, colour conversion and random test data.

Used by:
  - app.py                 (Flask, local dev / Render / any WSGI host)
  - api/index.py           (Vercel serverless, Flask)
  - netlify/functions/api.py (Netlify serverless, plain handler)
"""

import base64
import hashlib
import math
import random
import re
import secrets
import string
import uuid

VERSION = "1.0.0"

# ---------------------------------------------------------------------------
# Datasets
# ---------------------------------------------------------------------------

QUOTES = [
    {"text": "First, solve the problem. Then, write the code.", "author": "John Johnson", "category": "programming"},
    {"text": "Experience is the name everyone gives to their mistakes.", "author": "Oscar Wilde", "category": "general"},
    {"text": "In order to be irreplaceable, one must always be different.", "author": "Coco Chanel", "category": "general"},
    {"text": "Java is to JavaScript what car is to carpet.", "author": "Chris Heilmann", "category": "programming"},
    {"text": "Simplicity is the soul of efficiency.", "author": "Austin Freeman", "category": "programming"},
    {"text": "The best error message is the one that never shows up.", "author": "Thomas Fuchs", "category": "programming"},
    {"text": "Code is like humor. When you have to explain it, it's bad.", "author": "Cory House", "category": "programming"},
    {"text": "Fix the cause, not the symptom.", "author": "Steve Maguire", "category": "programming"},
    {"text": "Optimism is an occupational hazard of programming: feedback is the treatment.", "author": "Kent Beck", "category": "programming"},
    {"text": "It is not a bug, it is an undocumented feature.", "author": "Anonymous", "category": "programming"},
    {"text": "Talk is cheap. Show me the code.", "author": "Linus Torvalds", "category": "programming"},
    {"text": "Programs must be written for people to read, and only incidentally for machines to execute.", "author": "Harold Abelson", "category": "programming"},
    {"text": "The only way to go fast is to go well.", "author": "Robert C. Martin", "category": "programming"},
    {"text": "Deleted code is debugged code.", "author": "Jeff Sickel", "category": "programming"},
    {"text": "Before software can be reusable it first has to be usable.", "author": "Ralph Johnson", "category": "programming"},
    {"text": "The best way to predict the future is to invent it.", "author": "Alan Kay", "category": "general"},
    {"text": "Stay hungry, stay foolish.", "author": "Stewart Brand", "category": "general"},
    {"text": "Whether you think you can or you think you can't, you're right.", "author": "Henry Ford", "category": "motivation"},
    {"text": "The secret of getting ahead is getting started.", "author": "Mark Twain", "category": "motivation"},
    {"text": "It always seems impossible until it's done.", "author": "Nelson Mandela", "category": "motivation"},
    {"text": "Don't watch the clock; do what it does. Keep going.", "author": "Sam Levenson", "category": "motivation"},
    {"text": "The harder I work, the luckier I get.", "author": "Samuel Goldwyn", "category": "motivation"},
    {"text": "Success is not final, failure is not fatal: it is the courage to continue that counts.", "author": "Winston Churchill", "category": "motivation"},
    {"text": "Believe you can and you're halfway there.", "author": "Theodore Roosevelt", "category": "motivation"},
    {"text": "What we think, we become.", "author": "Buddha", "category": "motivation"},
    {"text": "The journey of a thousand miles begins with one step.", "author": "Lao Tzu", "category": "motivation"},
    {"text": "Simplicity is the ultimate sophistication.", "author": "Leonardo da Vinci", "category": "general"},
    {"text": "Imagination is more important than knowledge.", "author": "Albert Einstein", "category": "general"},
    {"text": "The function of education is to teach one to think intensively and to think critically.", "author": "Martin Luther King Jr.", "category": "general"},
    {"text": "I have not failed. I've just found 10,000 ways that won't work.", "author": "Thomas Edison", "category": "motivation"},
    {"text": "A journey of a thousand sites begins with a single click.", "author": "Anonymous", "category": "programming"},
    {"text": "There are only 10 kinds of people: those who understand binary and those who don't.", "author": "Anonymous", "category": "programming"},
    {"text": "Debugging is like being the detective in a crime movie where you are also the murderer.", "author": "Filipe Fortes", "category": "programming"},
    {"text": "A SQL query goes into a bar, sees two tables and asks: Mind if I join you?", "author": "Anonymous", "category": "programming"},
    {"text": "To understand recursion, you must first understand recursion.", "author": "Anonymous", "category": "programming"},
    {"text": "There are two hard things in computer science: cache invalidation, naming things, and off-by-one errors.", "author": "Phil Karlton (adapted)", "category": "programming"},
]

JOKES = [
    {"text": "Why do programmers prefer dark mode? Because light attracts bugs.", "category": "programming"},
    {"text": "A SQL query walks into a bar and sees two tables. It asks: Mind if I JOIN you?", "category": "programming"},
    {"text": "There are only 10 types of people in the world: those who understand binary and those who don't.", "category": "programming"},
    {"text": "Why did the developer go broke? Because he used up all his cache.", "category": "programming"},
    {"text": "I told my computer I needed a break, and now it won't stop sending me KitKat ads.", "category": "general"},
    {"text": "Why do Java developers wear glasses? Because they don't C#.", "category": "programming"},
    {"text": "A programmer's partner says: Go to the store and get a loaf of bread. If they have eggs, get a dozen. The programmer comes home with 12 loaves of bread.", "category": "programming"},
    {"text": "Real programmers count from 0.", "category": "programming"},
    {"text": "Why did the function break up with the loop? It felt like it was going in circles.", "category": "programming"},
    {"text": "I would tell you a UDP joke, but you might not get it.", "category": "programming"},
    {"text": "A TCP packet walks into a bar and says: I'd like a beer. The bartender replies: You want a beer? The packet says: Yes, I'd like a beer.", "category": "programming"},
    {"text": "Why did the programmer quit his job? Because he didn't get arrays.", "category": "programming"},
    {"text": "There are two ways to write error-free programs. Only the third one works.", "category": "programming"},
    {"text": "What is a programmer's favourite hangout place? Foo Bar.", "category": "programming"},
    {"text": "Why did the database administrator leave his wife? She had one-to-many relationships.", "category": "programming"},
    {"text": "I used to be a programmer, but then I lost my domain.", "category": "general"},
    {"text": "Debugging: Being the detective in a crime movie where you are also the murderer.", "category": "programming"},
    {"text": "Why did the developer go to therapy? Too many unresolved issues.", "category": "programming"},
    {"text": "A bug in the code is just a feature that hasn't been documented yet.", "category": "programming"},
    {"text": "I asked the IT guy to fix my computer. He said: Have you tried turning it off and on again? I said: That's my relationship advice too.", "category": "general"},
    {"text": "Why did the scarecrow win an award? Because he was outstanding in his field.", "category": "general"},
    {"text": "I told my wife she was drawing her eyebrows too high. She looked surprised.", "category": "general"},
    {"text": "Why don't scientists trust atoms? Because they make up everything.", "category": "general"},
    {"text": "What do you call a fish without eyes? A fsh.", "category": "general"},
    {"text": "Why did the coffee file a police report? It got mugged.", "category": "general"},
    {"text": "How does a penguin build its house? Igloos it together.", "category": "general"},
    {"text": "Why did the math book look so sad? It had too many problems.", "category": "general"},
    {"text": "I used to hate facial hair, but then it grew on me.", "category": "general"},
    {"text": "Why did the bicycle fall over? Because it was two-tired.", "category": "general"},
    {"text": "What did the ocean say to the beach? Nothing, it just waved.", "category": "general"},
]

FACTS = [
    {"text": "The first computer bug was a real moth found taped into a logbook at Harvard in 1947.", "category": "tech"},
    {"text": "The first 1GB hard drive, IBM's 3380 from 1980, weighed over 200 kg and cost around $40,000.", "category": "tech"},
    {"text": "The QWERTY keyboard layout was designed in the 1870s to slow typists down so typewriter keys would not jam.", "category": "tech"},
    {"text": "The first programmer was Ada Lovelace, who wrote an algorithm for Charles Babbage's Analytical Engine in the 1840s.", "category": "tech"},
    {"text": "More than 90% of the world's currency exists only on computers.", "category": "tech"},
    {"text": "The first domain name ever registered was symbolics.com, on 15 March 1985.", "category": "tech"},
    {"text": "Python is named after the British comedy group Monty Python, not the snake.", "category": "tech"},
    {"text": "The Firefox logo is actually a red panda, not a fox.", "category": "tech"},
    {"text": "NASA still uses some systems running code written in the 1970s.", "category": "tech"},
    {"text": "The first webcam watched a coffee pot at Cambridge University so researchers would not walk to an empty pot.", "category": "tech"},
    {"text": "Google's first server was built from LEGO bricks.", "category": "tech"},
    {"text": "The word 'robot' comes from the Czech word 'robota', meaning forced labour.", "category": "tech"},
    {"text": "Around 4.5 billion people use the internet — over half the world's population.", "category": "tech"},
    {"text": "The first computer mouse was made of wood in 1964 by Douglas Engelbart.", "category": "tech"},
    {"text": "Email existed before the World Wide Web — the first email was sent in 1971.", "category": "tech"},
    {"text": "A single Google search uses more computing power than the entire Apollo 11 mission.", "category": "tech"},
    {"text": "The first YouTube video, 'Me at the zoo', was uploaded on 23 April 2005 and is only 19 seconds long.", "category": "tech"},
    {"text": "CAPTCHA stands for 'Completely Automated Public Turing test to tell Computers and Humans Apart'.", "category": "tech"},
    {"text": "The first iPhone had no copy and paste, no App Store and no 3G.", "category": "tech"},
    {"text": "Linux powers most of the world's servers and all of the top 500 supercomputers.", "category": "tech"},
    {"text": "The '@' symbol was used for centuries in commerce before Ray Tomlinson chose it for email addresses in 1971.", "category": "tech"},
    {"text": "The first computer virus, Creeper (1971), displayed the message 'I'M THE CREEPER: CATCH ME IF YOU CAN'.", "category": "tech"},
    {"text": "Wi-Fi does not stand for 'Wireless Fidelity' — it is a brand name with no official meaning.", "category": "tech"},
    {"text": "The Apollo Guidance Computer had about 0.004% of the processing power of a modern smartphone.", "category": "tech"},
]

LOREM_WORDS = (
    "lorem ipsum dolor sit amet consectetur adipiscing elit sed do eiusmod tempor incididunt "
    "ut labore et dolore magna aliqua enim ad minim veniam quis nostrud exercitation ullamco "
    "laboris nisi aliquip ex ea commodo consequat duis aute irure in reprehenderit voluptate "
    "velit esse cillum eu fugiat nulla pariatur excepteur sint occaecat cupidatat non proident "
    "sunt culpa qui officia deserunt mollit anim id est laborum"
).split()

FIRST_NAMES = ["Aarav", "Diya", "Rohan", "Priya", "Arjun", "Ananya", "Kabir", "Meera",
               "Vikram", "Sana", "Aditya", "Nisha", "Rahul", "Ishita", "Karan", "Tara",
               "Dev", "Aisha", "Nikhil", "Riya", "Manav", "Zoya", "Yash", "Simran"]
LAST_NAMES = ["Sharma", "Patel", "Singh", "Kumar", "Gupta", "Mehta", "Iyer", "Reddy",
              "Nair", "Das", "Verma", "Joshi", "Malhotra", "Chopra", "Bhatt", "Saxena"]
DOMAINS = ["example.com", "mail.io", "testmail.dev", "demo.org", "sample.net"]
CITIES = ["Mumbai", "Delhi", "Bengaluru", "Chennai", "Pune", "Jaipur", "Indore", "Lucknow"]
STREETS = ["MG Road", "Linking Road", "Brigade Road", "Park Street", "Anna Salai",
           "FC Road", "Sector 17", "Civil Lines", "Gandhi Nagar", "Lake View Road"]

POSITIVE_WORDS = {"good", "great", "excellent", "amazing", "awesome", "love", "loved",
                  "happy", "wonderful", "fantastic", "brilliant", "best", "nice", "perfect",
                  "beautiful", "enjoy", "fun", "easy", "fast", "helpful", "win", "success"}
NEGATIVE_WORDS = {"bad", "terrible", "awful", "hate", "hated", "sad", "worst", "horrible",
                  "poor", "slow", "broken", "fail", "failed", "bug", "crash", "error",
                  "difficult", "hard", "annoying", "useless", "disappointing", "wrong"}

# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------

def ok(data, status=200):
    return {"success": True, "data": data}, status


def err(code, message, status=400):
    return {"success": False, "error": {"code": code, "message": message}}, status


def pick(items, count=1):
    if count <= 1:
        return random.choice(items)
    return random.sample(items, min(count, len(items)))


def _int_param(params, name, default, minimum, maximum):
    raw = params.get(name, default)
    try:
        value = int(raw)
    except (TypeError, ValueError):
        raise ValueError(f"Parameter '{name}' must be an integer.")
    if value < minimum or value > maximum:
        raise ValueError(f"Parameter '{name}' must be between {minimum} and {maximum}.")
    return value


def _bool_param(params, name, default):
    raw = params.get(name, default)
    if isinstance(raw, bool):
        return raw
    return str(raw).lower() in ("1", "true", "yes", "y", "on")

# ---------------------------------------------------------------------------
# Endpoints (pure functions: params dict -> (body, status))
# ---------------------------------------------------------------------------

def index(_params=None):
    return ok({
        "name": "DevToolkit API",
        "version": VERSION,
        "description": "Quotes, jokes, tech facts, text tools and random test data for developers.",
        "endpoints": [
            "GET /v1/quotes/random", "GET /v1/quotes",
            "GET /v1/jokes/random", "GET /v1/jokes",
            "GET /v1/facts/random", "GET /v1/facts",
            "GET /v1/tools/password", "GET /v1/tools/uuid",
            "GET /v1/tools/hash", "GET /v1/tools/base64",
            "GET /v1/tools/lorem", "GET /v1/tools/slugify",
            "GET /v1/tools/case", "GET /v1/tools/color",
            "GET /v1/tools/random-user", "GET /v1/tools/random-number",
            "GET /v1/tools/dice", "GET /v1/tools/coinflip",
            "POST /v1/tools/text/analyze",
        ],
        "auth": "Send X-API-Key header or ?api_key=... (use 'demo' to try it). "
                "Requests via RapidAPI are authenticated by the RapidAPI gateway.",
    })


def health(_params=None):
    return ok({"status": "ok", "version": VERSION})


def quotes_random(params):
    category = params.get("category")
    pool = [q for q in QUOTES if not category or q["category"] == category.lower()]
    if not pool:
        return err("INVALID_CATEGORY", "Unknown category. Try: programming, motivation, general.",
                   400)
    return ok(pick(pool))


def quotes_list(params):
    try:
        limit = _int_param(params, "limit", 5, 1, 20)
    except ValueError as e:
        return err("INVALID_PARAM", str(e), 400)
    category = params.get("category")
    pool = [q for q in QUOTES if not category or q["category"] == category.lower()]
    if category and not pool:
        return err("INVALID_CATEGORY", "Unknown category. Try: programming, motivation, general.",
                   400)
    return ok({"count": min(limit, len(pool)), "quotes": pick(pool, limit)})


def jokes_random(params):
    category = params.get("category")
    pool = [j for j in JOKES if not category or j["category"] == category.lower()]
    if not pool:
        return err("INVALID_CATEGORY", "Unknown category. Try: programming, general.", 400)
    return ok(pick(pool))


def jokes_list(params):
    try:
        limit = _int_param(params, "limit", 5, 1, 20)
    except ValueError as e:
        return err("INVALID_PARAM", str(e), 400)
    return ok({"count": min(limit, len(JOKES)), "jokes": pick(JOKES, limit)})


def facts_random(params):
    return ok(pick(FACTS))


def facts_list(params):
    try:
        limit = _int_param(params, "limit", 5, 1, 20)
    except ValueError as e:
        return err("INVALID_PARAM", str(e), 400)
    return ok({"count": min(limit, len(FACTS)), "facts": pick(FACTS, limit)})


def password(params):
    try:
        length = _int_param(params, "length", 16, 4, 128)
    except ValueError as e:
        return err("INVALID_PARAM", str(e), 400)
    chars = string.ascii_lowercase
    if _bool_param(params, "uppercase", True):
        chars += string.ascii_uppercase
    if _bool_param(params, "digits", True):
        chars += string.digits
    if _bool_param(params, "symbols", True):
        chars += "!@#$%^&*()-_=+[]{}"
    pwd = "".join(secrets.choice(chars) for _ in range(length))
    return ok({"password": pwd, "length": length})


def uuid_gen(params):
    try:
        count = _int_param(params, "count", 1, 1, 20)
    except ValueError as e:
        return err("INVALID_PARAM", str(e), 400)
    ids = [str(uuid.uuid4()) for _ in range(count)]
    return ok({"uuid": ids[0]} if count == 1 else {"uuids": ids, "count": count})


def hash_text(params):
    text = params.get("text")
    if text is None:
        return err("MISSING_PARAM", "Query parameter 'text' is required.", 400)
    algo = (params.get("algorithm") or "sha256").lower()
    if algo not in hashlib.algorithms_guaranteed:
        return err("INVALID_PARAM",
                   f"Unknown algorithm '{algo}'. Try: md5, sha1, sha256, sha512.", 400)
    digest = hashlib.new(algo, text.encode("utf-8")).hexdigest()
    return ok({"algorithm": algo, "text": text, "hash": digest})


def base64_tool(params):
    text = params.get("text")
    if text is None:
        return err("MISSING_PARAM", "Query parameter 'text' is required.", 400)
    action = (params.get("action") or "encode").lower()
    try:
        if action == "encode":
            result = base64.b64encode(text.encode("utf-8")).decode("ascii")
        elif action == "decode":
            result = base64.b64decode(text.encode("ascii")).decode("utf-8")
        else:
            return err("INVALID_PARAM", "Parameter 'action' must be 'encode' or 'decode'.", 400)
    except Exception:
        return err("INVALID_PARAM", "Could not decode that base64 string.", 400)
    return ok({"action": action, "input": text, "result": result})


def lorem(params):
    try:
        paragraphs = _int_param(params, "paragraphs", 1, 1, 10)
        words = _int_param(params, "words", 0, 0, 500)
    except ValueError as e:
        return err("INVALID_PARAM", str(e), 400)
    if words:
        text = " ".join(random.choice(LOREM_WORDS) for _ in range(words))
        return ok({"paragraphs": [text]})
    out = []
    for _ in range(paragraphs):
        n = random.randint(40, 90)
        sentence = " ".join(random.choice(LOREM_WORDS) for _ in range(n))
        out.append(sentence.capitalize() + ".")
    return ok({"paragraphs": out, "count": paragraphs})


def slugify(params):
    text = params.get("text")
    if text is None:
        return err("MISSING_PARAM", "Query parameter 'text' is required.", 400)
    slug = re.sub(r"[^a-z0-9]+", "-", text.lower()).strip("-")
    return ok({"input": text, "slug": slug})


def case_convert(params):
    text = params.get("text")
    if text is None:
        return err("MISSING_PARAM", "Query parameter 'text' is required.", 400)
    style = (params.get("style") or "camel").lower()
    words = re.findall(r"[A-Za-z0-9]+", text)
    if not words:
        return err("INVALID_PARAM", "No words found in 'text'.", 400)
    low = [w.lower() for w in words]
    cap = [w.capitalize() for w in words]
    styles = {
        "camel": low[0] + "".join(cap[1:]),
        "pascal": "".join(cap),
        "snake": "_".join(low),
        "kebab": "-".join(low),
        "upper": " ".join(w.upper() for w in words),
        "lower": " ".join(low),
        "title": " ".join(cap),
        "constant": "_".join(w.upper() for w in words),
    }
    if style not in styles:
        return err("INVALID_PARAM",
                   "Unknown style. Try: camel, pascal, snake, kebab, upper, lower, title, constant.",
                   400)
    return ok({"input": text, "style": style, "result": styles[style]})


def color(params):
    hexv = params.get("hex")
    rgb = params.get("rgb")
    if hexv:
        h = hexv.lstrip("#")
        if not re.fullmatch(r"[0-9a-fA-F]{6}", h):
            return err("INVALID_PARAM", "Parameter 'hex' must be 6 hex digits, e.g. FF5733.", 400)
        r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    elif rgb:
        try:
            r, g, b = (int(x) for x in rgb.split(","))
        except ValueError:
            return err("INVALID_PARAM", "Parameter 'rgb' must be like '255,87,51'.", 400)
        if not all(0 <= v <= 255 for v in (r, g, b)):
            return err("INVALID_PARAM", "RGB values must be 0-255.", 400)
        h = f"{r:02X}{g:02X}{b:02X}"
    else:
        return err("MISSING_PARAM", "Provide ?hex=FF5733 or ?rgb=255,87,51.", 400)
    mx, mn = max(r, g, b) / 255, min(r, g, b) / 255
    l = (mx + mn) / 2
    if mx == mn:
        hue = sat = 0.0
    else:
        d = mx - mn
        sat = d / (2 - mx - mn) if l > 0.5 else d / (mx + mn)
        if mx == r / 255:
            hue = ((g - b) / 255 / d) % 6
        elif mx == g / 255:
            hue = (b - r) / 255 / d + 2
        else:
            hue = (r - g) / 255 / d + 4
        hue *= 60
    return ok({"hex": "#" + h, "rgb": {"r": r, "g": g, "b": b},
               "hsl": {"h": round(hue, 1), "s": round(sat * 100, 1), "l": round(l * 100, 1)}})


def random_user(params):
    try:
        count = _int_param(params, "count", 1, 1, 10)
    except ValueError as e:
        return err("INVALID_PARAM", str(e), 400)
    users = []
    for _ in range(count):
        first, last = random.choice(FIRST_NAMES), random.choice(LAST_NAMES)
        username = (first + last + str(random.randint(10, 99))).lower()
        city = random.choice(CITIES)
        users.append({
            "firstName": first, "lastName": last,
            "username": username,
            "email": f"{username}@{random.choice(DOMAINS)}",
            "phone": f"+91-{random.randint(70000, 99999)}-{random.randint(10000, 99999)}",
            "city": city,
            "address": f"{random.randint(1, 200)}, {random.choice(STREETS)}, {city}",
        })
    return ok(users[0] if count == 1 else {"users": users, "count": count})


def random_number(params):
    try:
        lo = _int_param(params, "min", 1, -1000000, 1000000)
        hi = _int_param(params, "max", 100, -1000000, 1000000)
        count = _int_param(params, "count", 1, 1, 50)
    except ValueError as e:
        return err("INVALID_PARAM", str(e), 400)
    if lo > hi:
        return err("INVALID_PARAM", "'min' must be less than or equal to 'max'.", 400)
    nums = [random.randint(lo, hi) for _ in range(count)]
    return ok({"number": nums[0]} if count == 1 else {"numbers": nums, "count": count})


def dice(params):
    try:
        sides = _int_param(params, "sides", 6, 2, 100)
        count = _int_param(params, "count", 1, 1, 20)
    except ValueError as e:
        return err("INVALID_PARAM", str(e), 400)
    rolls = [random.randint(1, sides) for _ in range(count)]
    return ok({"sides": sides, "rolls": rolls, "total": sum(rolls)})


def coinflip(_params=None):
    return ok({"result": random.choice(["heads", "tails"])})


def text_analyze(body):
    if not isinstance(body, dict) or not body.get("text"):
        return err("MISSING_PARAM", "POST a JSON body with a 'text' field.", 400)
    text = body["text"]
    words = re.findall(r"[A-Za-z0-9']+", text)
    sentences = [s for s in re.split(r"[.!?]+", text) if s.strip()]
    chars = len(text)
    chars_no_spaces = len(re.sub(r"\s", "", text))
    word_count = len(words)
    reading_minutes = round(word_count / 200, 2)
    # Flesch reading ease (rough syllable count)
    def syllables(w):
        w = re.sub(r"[^a-z]", "", w.lower())
        if not w:
            return 0
        count = len(re.findall(r"[aeiouy]+", w))
        if w.endswith("e"):
            count -= 1
        return max(count, 1)
    syl = sum(syllables(w) for w in words) or 1
    if word_count and sentences:
        flesch = 206.835 - 1.015 * (word_count / len(sentences)) - 84.6 * (syl / word_count)
    else:
        flesch = 0.0
    low = {w.lower().strip(".,!?") for w in words}
    pos = len(low & POSITIVE_WORDS)
    neg = len(low & NEGATIVE_WORDS)
    sentiment = "positive" if pos > neg else ("negative" if neg > pos else "neutral")
    return ok({
        "characters": chars, "charactersNoSpaces": chars_no_spaces,
        "words": word_count, "sentences": len(sentences),
        "readingTimeMinutes": reading_minutes,
        "fleschReadingEase": round(flesch, 1),
        "sentiment": sentiment,
        "positiveWords": pos, "negativeWords": neg,
        "averageWordLength": round(sum(len(w) for w in words) / word_count, 2) if word_count else 0,
    })

# ---------------------------------------------------------------------------
# Router: (method, path) -> handler
# ---------------------------------------------------------------------------

ROUTES = {
    ("GET", "/v1"): index,
    ("GET", "/v1/"): index,
    ("GET", "/v1/health"): health,
    ("GET", "/v1/quotes/random"): quotes_random,
    ("GET", "/v1/quotes"): quotes_list,
    ("GET", "/v1/jokes/random"): jokes_random,
    ("GET", "/v1/jokes"): jokes_list,
    ("GET", "/v1/facts/random"): facts_random,
    ("GET", "/v1/facts"): facts_list,
    ("GET", "/v1/tools/password"): password,
    ("GET", "/v1/tools/uuid"): uuid_gen,
    ("GET", "/v1/tools/hash"): hash_text,
    ("GET", "/v1/tools/base64"): base64_tool,
    ("GET", "/v1/tools/lorem"): lorem,
    ("GET", "/v1/tools/slugify"): slugify,
    ("GET", "/v1/tools/case"): case_convert,
    ("GET", "/v1/tools/color"): color,
    ("GET", "/v1/tools/random-user"): random_user,
    ("GET", "/v1/tools/random-number"): random_number,
    ("GET", "/v1/tools/dice"): dice,
    ("GET", "/v1/tools/coinflip"): coinflip,
    ("POST", "/v1/tools/text/analyze"): text_analyze,
}


def handle(method, path, params=None, body=None, headers=None):
    """Route one request. Returns (body_dict, status)."""
    params = params or {}
    headers = headers or {}
    # Health + index are public; everything else needs a key (or RapidAPI gateway).
    public = (method, path) in (("GET", "/v1"), ("GET", "/v1/"), ("GET", "/v1/health"))
    if not public:
        key = (headers.get("x-api-key") or headers.get("X-API-Key")
               or params.get("api_key"))
        via_rapidapi = bool(headers.get("x-rapidapi-key") or headers.get("X-RapidAPI-Key")
                            or headers.get("x-rapidapi-proxy-secret"))
        if not via_rapidapi and key not in ("demo", "devtoolkit-demo"):
            return err("UNAUTHORIZED",
                       "Missing or invalid API key. Send X-API-Key header or ?api_key=demo.",
                       401)
    handler = ROUTES.get((method, path.rstrip("/") if path != "/" else path))
    if handler is None:
        # also try exact path (for trailing-slash routes)
        handler = ROUTES.get((method, path))
    if handler is None:
        return err("NOT_FOUND", f"No endpoint {method} {path}. See GET /v1 for the list.", 404)
    try:
        if method == "POST":
            return handler(body or {})
        return handler(params)
    except Exception as exc:  # pragma: no cover - safety net
        return err("INTERNAL_ERROR", f"Unexpected error: {exc}", 500)
