import json
from pathlib import Path
import pandas as pd
import streamlit as st

LOG = Path.home() / "my-honeypot/var/log/cowrie/cowrie.json"

st.title("Honeynet Lab Dashboard")
st.button("Refresh")

df = pd.DataFrame(json.loads(line) for line in LOG.read_text().splitlines() if line)
df = df.reindex(columns=["timestamp", "eventid", "src_ip", "username", "password", "input"])

logins = df[df.eventid.str.startswith("cowrie.login")]
commands = df[df.eventid == "cowrie.command.input"]

a, b, c = st.columns(3)
a.metric("Login attempts", len(logins))
b.metric("Failed logins", int((logins.eventid == "cowrie.login.failed").sum()))
c.metric("Commands typed", len(commands))

st.subheader("Most tried passwords")
st.bar_chart(logins.password.value_counts().head(10))

st.subheader("Recent commands")
st.dataframe(commands[["timestamp", "src_ip", "input"]].tail(20))

WEB = Path.home() / "web.log"
st.subheader("Web login attempts")
if WEB.exists():
    web = pd.DataFrame(json.loads(line) for line in WEB.read_text().splitlines() if line)
    tries = web[web.method == "POST"]
    st.metric("Web logins tried", len(tries))
    st.dataframe(tries[["timestamp", "src_ip", "username", "password"]].tail(20))
else:
    st.write("No web visits yet.")
