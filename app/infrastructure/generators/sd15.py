from diffusers import StableDiffusionPipeline
import torch
from app.infrastructure.generators.base import BaseDiffusersGenerator


class SD15Generator(BaseDiffusersGenerator):
    def __init__(self, device: str = None):
        super().__init__("runwayml/stable-diffusion-v1-5", device)

    def _load_pipeline(self):
        pipe = StableDiffusionPipeline.from_pretrained(
            self._model_id,
            torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
            safety_checker=True,  # Enabled for content filtering
        )
        pipe.to(self.device)
        return pipe
