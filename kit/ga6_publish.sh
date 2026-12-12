#!/usr/bin/env bash
# Usage: bash ga6_publish.sh <dir with report.json + extract.txt>   -> prints the commit permalink
# Pushes to the public repo with a write deploy key that only works for that one repo.
set -euo pipefail
SRC="$1"; REPO_DIR=/opt/data/ga6/repo; KEY=/opt/data/secrets/ga6_deploy_key
export GIT_SSH_COMMAND="ssh -i $KEY -o IdentitiesOnly=yes -o StrictHostKeyChecking=accept-new"
[ -d "$REPO_DIR/.git" ] || git clone -q git@github.com:partho-iitm/tds-ga6-night-chart.git "$REPO_DIR"
cd "$REPO_DIR"; git pull -q --rebase
python3 - "$SRC" <<'PY'
import json, sys, os
sys.path.insert(0, "/opt/data/ga6/kit")
from ga6_common import auth
src = sys.argv[1]; a = auth()
r = json.load(open(os.path.join(src, "report.json")))
assert r.get("assignment") and r.get("values"), "report.json needs assignment and values"
assert all(isinstance(v, int) for v in r["values"].values()), "values must be integers"
for name in ("report.json", "extract.txt"):
    t = open(os.path.join(src, name)).read()
    assert a["quizSign"] not in t and a["email"].lower() not in t.lower() and "quizSign" not in t, name + " leaks token/email"
PY
cp "$SRC/report.json" "$SRC/extract.txt" .
ASSIGN=$(python3 -c 'import json;print(json.load(open("report.json"))["assignment"])')
N=$(python3 -c 'import json;print(len(json.load(open("report.json"))["values"]))')
printf '# TDS GA6: The chart without a CSV\n\nAssignment `%s`: %s date values, extracted %s by the Hermes agent (unattended cron job).\n\n- `report.json`: whole-dollar revenue per date code\n- `extract.txt`: extraction script / reproducible agent instructions\n' "$ASSIGN" "$N" "$(date -u +%FT%TZ)" > README.md
git add report.json extract.txt README.md
git -c user.name=partho-iitm -c user.email=partho-iitm@users.noreply.github.com commit -q -m "report $ASSIGN" || true
git push -q
echo "https://github.com/partho-iitm/tds-ga6-night-chart/blob/$(git rev-parse HEAD)/report.json"
