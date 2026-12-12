# Writes the private chart URL to /opt/data/ga6/work/chart-url.txt (mode 600) for the browser step. Never echo it.
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ga6_common import BASE, qs
os.makedirs("/opt/data/ga6/work", exist_ok=True)
p = "/opt/data/ga6/work/chart-url.txt"
with open(p, "w") as f:
    f.write(f"{BASE}/questionData?{qs()}")
os.chmod(p, 0o600)
print("chart URL written to " + p)
