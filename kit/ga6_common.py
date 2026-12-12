# Shared helpers for the GA6 night-chart job on Hermes. Reads the sign-in token from a private file; never prints it.
import json, os, urllib.request, urllib.parse
BASE = "https://exam.sanand.workers.dev"
QID = "q-night-chart-server"
AUTH_FILE = os.environ.get("GA6_AUTH", "/opt/data/secrets/ga6-auth.json")

def auth():
    with open(AUTH_FILE) as f:
        return json.load(f)

def qs():
    a = auth()
    return urllib.parse.urlencode({"email": a["email"], "quizSign": a["quizSign"], "questionId": QID})

def scrub(s):
    a = auth()
    return str(s).replace(a["quizSign"], "<TOKEN>").replace(a["email"], "<EMAIL>")

def get_json(path):
    req = urllib.request.Request(f"{BASE}{path}?{qs()}", headers={"Cache-Control": "no-store", "User-Agent": "ga6-watch"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.load(r)

def post_json(path, body):
    req = urllib.request.Request(f"{BASE}{path}", data=json.dumps(body).encode(), method="POST",
                                 headers={"Content-Type": "application/json", "User-Agent": "ga6-watch"})
    try:
        with urllib.request.urlopen(req, timeout=60) as r:
            return r.status, json.load(r)
    except urllib.error.HTTPError as e:
        return e.code, json.loads(e.read() or b"{}")
