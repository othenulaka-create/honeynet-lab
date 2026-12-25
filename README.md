# Honeynet Lab

A small honeynet with an SSH decoy, a fake web login, a live dashboard and alerts, started with one command.

```mermaid
flowchart LR
    A[Attacker] -->|SSH 2222| S[Cowrie SSH decoy]
    A -->|HTTP 8080| W[Fake login page]
    S --> L[(Logs)]
    W --> L
    L --> D[Streamlit dashboard]
    L --> N[Alerts]
```

## Features
- Fake Linux server with a custom hostname and login rules
- Bait files that raise an alert when a command names them
- Web decoy that records sign-in attempts
- Dashboard showing logins, passwords and commands

## Run it
Needs Docker and Docker Compose.

    git clone https://github.com/othenulaka-create/honeynet-lab.git
    cd honeynet-lab
    sudo docker compose up -d --build

- SSH: `ssh -p 2222 root@localhost` (password `admin123`)
- Web: http://localhost:8080
- Dashboard: http://localhost:8501
- Alerts: `sudo docker compose logs alerts`

## Dashboard
![Dashboard](dashboard.png)

## Safety
For learning. Ports are bound to localhost only. All credentials are fake.

## I learned how a honeypot records attacker behaviour, how to turn logs into a dashboard and alerts, and how to package services with Docker. I also debugged a failed build and a crashing container, and learned to keep keys and personal details out of Git. I learned
- 
