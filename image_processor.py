cat > src/vision/image_processor.py << 'EOF'
from pathlib import Path
from typing import Union
from PIL import Image
import numpy as np

class ImageProcessor:
    def __init__(self, target_size: tuple = (512, 512)):
        self.target_size = target_size
    
    def load_image(self, image_source: Union[str, Path], modality: str = None) -> Image.Image:
        path = Path(image_source)
        if not path.exists():
            raise FileNotFoundError(f"Image not found: {path}")
        image = Image.open(path).convert("RGB")
        return image.resize(self.target_size, Image.Resampling.LANCZOS)
    
    def preprocess(self, image: Image.Image) -> Image.Image:
        return image  # Simple passthrough for now
    
    def get_image_metadata(self, image: Image.Image) -> dict:
        return {"size": image.size, "mode": image.mode}
EOF