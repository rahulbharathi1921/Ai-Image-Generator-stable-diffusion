from dataclasses import dataclass, field
from typing import Optional

@dataclass
class ImageConfig:
    prompt: str
    negative_prompt: Optional[str] = ""
    width: int = 512
    height: int = 512
    cfg_scale: float = 7.5
    steps: int = 25
    seed: Optional[int] = None
    style: Optional[str] = None

@dataclass
class ImageResult:
    image: any  # PIL.Image.Image
    config: ImageConfig
    metadata: dict = field(default_factory=dict)
