from app.infrastructure.generators.sd15 import SD15Generator
from app.infrastructure.generators.sdxl import SDXLGenerator
from app.infrastructure.generators.openjourney import OpenJourneyGenerator

def get_generator(model_type: str, device: str = None):
    model_type = model_type.lower()
    if "sdxl" in model_type:
        return SDXLGenerator(device)
    elif "openjourney" in model_type:
        return OpenJourneyGenerator(device)
    else:
        # Default to SD 1.5
        return SD15Generator(device)
