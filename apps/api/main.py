from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "RoBee Gemini dashboard"}

@app.get("/api/health")
def health():
    return {"status": "ok"}
