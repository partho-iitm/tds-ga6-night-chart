# Hermes cron --monitor-script. Output must be STABLE: it only changes when a window opens/closes or the score changes,
# so the agent wakes only then. Prints nothing secret.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ga6_common import get_json, scrub
try:
    s = get_json("/night-chart-status")
    if s.get("active") and float(s.get("score") or 0) < 1:
        print(f"GA6 NIGHT CHART OPEN deadline={s.get('deadline')} best_score={s.get('score')}")
    else:
        print(f"closed best_score={s.get('score')} closed_windows={len(s.get('history') or [])}")
except Exception as e:
    print("status_error " + type(e).__name__)   # stable-ish; no details that change every tick
