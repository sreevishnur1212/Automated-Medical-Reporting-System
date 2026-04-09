cat > src/nlp/report_generator.py << 'EOF'
from src.nlp.templates import MedicalReport, Finding, Impression
from typing import List, Dict

class ReportGenerator:
    def __init__(self, config):
        self.config = config
    
    def create_report(self, findings: List[Dict], modality: str, patient_id: str, image_metadata: Dict) -> MedicalReport:
        finding_objs = [
            Finding(finding=f["finding"], location=f.get("location"), confidence=f["confidence"])
            for f in findings
        ]
        
        impression_text = "No acute abnormality detected." if not findings else \
            f"Findings suggestive of {findings[0]['finding']} in {findings[0].get('location', 'unspecified location')}."
        
        return MedicalReport(
            patient_id=patient_id,
            modality=modality,
            findings=finding_objs,
            impression=Impression(summary=impression_text, most_likely_diagnosis=findings[0]["finding"] if findings else None),
            model_used="medical-vision-model"
        )
EOF