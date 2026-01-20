from __future__ import annotations
from datetime import datetime
from packages.robee_core.interfaces import FrameImage, InspectionResult, Finding

class StubVisionAnalyzer:
    def analyze_frame(self, frame: FrameImage) -> InspectionResult:
        # Placeholder implementation until we wire in open-source models.
        return InspectionResult(
            hive_id=frame.hive_id,
            frame_id=frame.frame_id,
            findings=[
                Finding(kind="varroa", confidence=0.01, details={"note": "stub"}),
            ],
            notes=f"Stub analysis at {datetime.utcnow().isoformat()}Z",
        )
