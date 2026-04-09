cat > src/main.py << 'EOF'
#!/usr/bin/env python3
import argparse
from pathlib import Path
from src.agent import MedicalReportingAgent
from src.utils.config import Config

def main():
    parser = argparse.ArgumentParser(description="Medical Reporting Agent")
    parser.add_argument("input", help="Image path")
    parser.add_argument("--modality", choices=["xray", "ct", "mri"], default="xray")
    parser.add_argument("--patient-id", required=True)
    parser.add_argument("--output", "-o", help="Output JSON path")
    
    args = parser.parse_args()
    
    config = Config()
    agent = MedicalReportingAgent(config)
    
    report = agent.analyze_image(args.input, args.modality, args.patient_id)
    
    output_path = Path(args.output or f"report_{args.patient_id}.json")
    with open(output_path, "w") as f:
        f.write(report.to_json())
    
    print(f"\n✅ Report saved: {output_path}\n")
    print(report.to_markdown())

if __name__ == "__main__":
    main()
EOF