from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def root():
    return {"message": "RoBee Gemini dashboard"}

@app.get("/api/health")
def health():
    return {"status": "ok"}

from packages.robee_adapters.vision_stub import StubVisionAnalyzer
from packages.robee_core.interfaces import FrameImage

@app.get("/api/test/vision")
def test_vision():
    analyzer = StubVisionAnalyzer()
    frame = FrameImage(
        hive_id="hive-1",
        frame_id="frame-3",
        image_path="data/sample.jpg",
        captured_at_iso="2026-01-20T00:00:00Z",
    )
    result = analyzer.analyze_frame(frame)
    return result.__dict__ | {"findings": [f.__dict__ for f in result.findings]}
