from abc import ABC, abstractmethod
from app.core.entities import ImageConfig, ImageResult

class ImageGenerator(ABC):
    @abstractmethod
    def generate(self, config: ImageConfig) -> ImageResult:
        """Generates an image based on the provided configuration."""
        pass

    @property
    @abstractmethod
    def model_id(self) -> str:
        """Returns the ID of the model used by the generator."""
        pass
