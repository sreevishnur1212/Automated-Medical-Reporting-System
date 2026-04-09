cat > src/agent.py << 'EOF'
import time
import logging
from src.vision.image_processor import ImageProcessor
from src.vision.models import VisionModel
from src.nlp.report_generator import ReportGenerator
from src.nlp.templates import MedicalReport
from src.utils.config import Config

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class MedicalReportingAgent:
    def __init__(self, config: Config):
        self.config = config
        self.image_processor = ImageProcessor()
        self.vision_model = None
        self.report_generator = ReportGenerator(config)
    
    def analyze_image(self, image_path: str, modality: str, patient_id: str) -> MedicalReport:
        start_time = time.time()
        
        logger.info(f"Loading image: {image_path}")
        image = self.image_processor.load_image(image_path, modality)
        processed = self.image_processor.preprocess(image)
        
        logger.info(f"Running vision model for {modality}")
        if self.vision_model is None:
            self.vision_model = VisionModel(modality=modality).load()
        
        findings = self.vision_model.detect_abnormalities(processed, self.config.confidence_threshold)
        
        logger.info(f"Generating report for patient {patient_id}")
        report = self.report_generator.create_report(
            findings=findings,
            modality=modality,
            patient_id=patient_id,
            image_metadata=self.image_processor.get_image_metadata(image)
        )
        
        report.processing_time_ms = int((time.time() - start_time) * 1000)
        report.model_used = self.vision_model.model_name
        
        logger.info(f"✅ Report generated in {report.processing_time_ms}ms")
        return report
EOF