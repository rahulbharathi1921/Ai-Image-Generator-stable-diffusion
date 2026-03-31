import torch
from app.core.interfaces import ImageGenerator
from app.core.entities import ImageConfig, ImageResult
from abc import abstractmethod

class BaseDiffusersGenerator(ImageGenerator):
    def __init__(self, model_id: str, device: str = None):
        self._model_id = model_id
        self.device = device or ("cuda" if torch.cuda.is_available() else "cpu")
        self.pipe = self._load_pipeline()

    @abstractmethod
    def _load_pipeline(self):
        """Implement model-specific pipeline loading."""
        pass

    @property
    def model_id(self) -> str:
        return self._model_id

    def generate(self, config: ImageConfig) -> ImageResult:
        generator = None
        if config.seed is not None:
            generator = torch.Generator(device=self.device).manual_seed(config.seed)

        # Style suffix application if necessary (handled by config)
        prompt = config.prompt
        if config.style:
             prompt = f"{prompt}, {config.style}"

        result = self.pipe(
            prompt=prompt,
            negative_prompt=config.negative_prompt,
            width=config.width,
            height=config.height,
            guidance_scale=config.cfg_scale,
            num_inference_steps=config.steps,
            generator=generator
        )

        return ImageResult(
            image=result.images[0],
            config=config,
            metadata={"device": self.device, "model_id": self.model_id}
        )
