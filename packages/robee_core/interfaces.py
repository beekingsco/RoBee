from __future__ import annotations
from dataclasses import dataclass
from typing import Protocol, List, Optional, Dict, Any

@dataclass
class FrameImage:
    hive_id: str
    frame_id: str
    image_path: str
    captured_at_iso: str

@dataclass
class Finding:
    kind: str                 # e.g., "varroa", "tropilaelaps", "queen_cells", "brood_pattern"
    confidence: float         # 0.0 - 1.0
    details: Dict[str, Any]   # flexible payload for module outputs

@dataclass
class InspectionResult:
    hive_id: str
    frame_id: str
    findings: List[Finding]
    notes: Optional[str] = None

class VisionAnalyzer(Protocol):
    def analyze_frame(self, frame: FrameImage) -> InspectionResult:
        ...
