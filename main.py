import itertools
import threading
import time
from contextlib import asynccontextmanager

import httpx
from fastapi import FastAPI, HTTPException

sites = {}
ids = itertools.count(1)

def check(url):
    start = time.time()
    try:
        response = httpx.get(url, timeout=5, follow_redirects=True)
        status = "UP" if response.status_code < 400 else "DOWN"
    except (httpx.HTTPError, httpx.InvalidURL):
        return {"status": "DOWN", "response_ms": None}
    return {"status": status, "response_ms": round((time.time() - start) * 1000)}

def check_forever():
    while True:
        time.sleep(60)
        for site in list(sites.values()):
            site.update(check(site["url"]))

@asynccontextmanager
async def lifespan(app):
    threading.Thread(target=check_forever, daemon=True).start()
    yield

app = FastAPI(lifespan=lifespan)

@app.post("/sites")
def add_site(url: str):
    if not url.startswith(("http://", "https://")):
        raise HTTPException(400, "URL must start with http:// or https://")
    site_id = next(ids)
    sites[site_id] = {"url": url, **check(url)}
    return {"id": site_id, **sites[site_id]}

@app.get("/sites")
def list_sites():
    return sites

@app.delete("/sites/{site_id}")
def delete_site(site_id: int):
    if sites.pop(site_id, None) is None:
        raise HTTPException(404, "Site not found")
    return {"deleted": site_id}

@app.get("/")
def home():
    return {"message": "Uptime monitor is running"}