# Uptime Monitor
Checks every minute whether websites are up and records response times.

## Tech
Python, FastAPI, pytest, Docker, Jenkins

## Pipeline
Push to GitHub → Jenkins → Test → Build image → Deploy container

## Run it
```bash
docker build -t uptime-monitor .
docker run --rm -p 8000:8000 uptime-monitor
```
Open http://127.0.0.1:8000/docs