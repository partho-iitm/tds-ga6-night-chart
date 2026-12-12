# Usage: python3 ga6_submit.py https://github.com/partho-iitm/tds-ga6-night-chart/blob/<COMMIT>/report.json
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ga6_common import auth, post_json, scrub
url = sys.argv[1].strip()
if not re.fullmatch(r"https://github\.com/[^/]+/[^/]+/blob/[0-9a-f]{40}/report\.json", url):
    sys.exit("URL must be a commit permalink: https://github.com/OWNER/REPO/blob/<40-hex SHA>/report.json")
a = auth()
code, j = post_json("/night-chart-submit", {"email": a["email"], "quizSign": a["quizSign"], "url": url})
print(scrub(f"HTTP {code}: {j}"))
