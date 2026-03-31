from diffusers import StableDiffusionPipeline
import torch
from app.infrastructure.generators.base import BaseDiffusersGenerator

class OpenJourneyGenerator(BaseDiffusersGenerator):
    def __init__(self, device: str = None):
        super().__init__("prompthero/openjourney-v4", device)

    def _load_pipeline(self):
        pipe = StableDiffusionPipeline.from_pretrained(
            self._model_id,
            torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
            use_safetensors=True
        )
        pipe.to(self.device)
        return pipe
