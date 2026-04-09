cat > src/nlp/templates.py << 'EOF'
from pydantic import BaseModel, Field
from datetime import datetime
from typing import List, Optional
from uuid6 import uuid6

class Finding(BaseModel):
    finding: str
    location: Optional[str]
    confidence: float

class Impression(BaseModel):
    summary: str
    most_likely_diagnosis: Optional[str] = None

class MedicalReport(BaseModel):
    report_id: str = Field(default_factory=lambda: str(uuid6()))
    patient_id: str
    modality: str
    study_date: datetime = Field(default_factory=datetime.now)
    findings: List[Finding]
    impression: Impression
    model_used: str
    processing_time_ms: Optional[int] = None
    
    def to_json(self, indent: int = 2) -> str:
        return self.model_dump_json(indent=indent)
    
    def to_markdown(self) -> str:
        md = f"# Medical Report: {self.report_id}\n\n"
        md += f"**Patient**: {self.patient_id} | **Modality**: {self.modality}\n\n"
        md += "## Findings\n"
        for f in self.findings:
            md += f"- **{f.finding}** ({f.location}) - {f.confidence:.0%} confidence\n"
        md += f"\n## Impression\n{self.impression.summary}\n"
        return md
EOF