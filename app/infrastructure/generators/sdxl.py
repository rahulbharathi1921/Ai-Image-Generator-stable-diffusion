from diffusers import StableDiffusionXLPipeline
import torch
from app.infrastructure.generators.base import BaseDiffusersGenerator

class SDXLGenerator(BaseDiffusersGenerator):
    def __init__(self, device: str = None):
        super().__init__("stabilityai/stable-diffusion-xl-base-1.0", device)

    def _load_pipeline(self):
        pipe = StableDiffusionXLPipeline.from_pretrained(
            self._model_id,
            torch_dtype=torch.float16 if self.device == "cuda" else torch.float32,
            use_safetensors=True
        )
        pipe.to(self.device)
        
        # Memory optimizations for SDXL
        if self.device == "cuda":
            pipe.enable_model_cpu_offload() 
            # Or use pipe.enable_sequential_cpu_offload() for very low VRAM
        
        return pipe
