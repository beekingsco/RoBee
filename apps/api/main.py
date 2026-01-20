from fastapi import FastAPI
from fastapi.staticfiles import StaticFiles

app = FastAPI(title="RoBee Gemini Edge API")

# Serve the dashboard
app.mount("/", StaticFiles(directory="apps/dashboard", html=True), name="dashboard")

@app.get("/api/health")
def health():
    return {"status": "ok", "device": "gemini"}
