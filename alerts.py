import json, time
from pathlib import Path

LOG = Path.home() / "my-honeypot/var/log/cowrie/cowrie.json"
BAIT = ("passwords.txt", "backup.sh")

def check(e):
    if e.get("eventid") == "cowrie.login.success":
        return f"LOGIN as {e.get('username')}"
    if e.get("eventid") == "cowrie.command.input":
        if any(name in e.get("input", "") for name in BAIT):
            return f"BAIT TOUCHED: {e['input']}"

print("Watching for attackers... Ctrl+C to stop")
with LOG.open() as f:
    f.seek(0, 2)  # skip old events
    while True:
        pos = f.tell()
        line = f.readline()
        if not line.endswith("\n"):
            f.seek(pos)
            time.sleep(1)
            continue
        e = json.loads(line)
        msg = check(e)
        if msg:
            alert = f"{e['timestamp']}  {e['src_ip']}  {msg}"
            print("\a" + alert, flush=True)
            with open("alerts.log", "a") as out:
                out.write(alert + "\n")
