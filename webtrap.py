import json
from datetime import datetime, timezone
from pathlib import Path
from flask import Flask, request

app = Flask(__name__)
LOG = Path.home() / "web.log"  # kept outside the repo

PAGE = """<title>Backup Portal</title>
<body style="font-family:sans-serif;max-width:300px;margin:80px auto">
<h2>Finance Backup Portal</h2><p>{msg}</p>
<form method="post">
<input name="username" placeholder="Username"><br><br>
<input name="password" type="password" placeholder="Password"><br><br>
<button>Sign in</button></form>"""

@app.route("/", methods=["GET", "POST"])
def login():
    event = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "src_ip": request.remote_addr,
        "method": request.method,
        "username": request.form.get("username", "")[:100],
        "password": request.form.get("password", "")[:100],
    }
    with LOG.open("a") as f:
        f.write(json.dumps(event) + "\n")
    return PAGE.format(msg="Invalid credentials" if request.method == "POST" else "")

app.run(host=__import__("os").getenv("BIND", "127.0.0.1"), port=8080)
