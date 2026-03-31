import streamlit as st
import torch
import re
import logging
from PIL import Image
from app.core.entities import ImageConfig
from app.infrastructure.factory import get_generator
import io

# Configure logging for internal error tracking
logger = logging.getLogger(__name__)

# Page Config
st.set_page_config(
    page_title="AI Image Generator Pro",
    page_icon="🎨",
    layout="wide",
    initial_sidebar_state="expanded",
)

# Custom Styling
st.markdown(
    """
<style>
    .main {
        background-color: #0e1117;
    }
    .stButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #4CAF50;
        color: white;
    }
    .stDownloadButton>button {
        width: 100%;
        border-radius: 5px;
        height: 3em;
        background-color: #2196F3;
        color: white;
    }
</style>
""",
    unsafe_allow_html=True,
)


# Cache Resource for Model Loading
@st.cache_resource(show_spinner="Loading AI Model... This may take a few minutes.")
def load_model(model_name: str):
    return get_generator(model_name)


# Input validation constants
MAX_PROMPT_LENGTH = 1000
DANGEROUS_PATTERNS = re.compile(
    r"(<script|javascript:|data:|vbscript:|on\w+\s*=)", re.IGNORECASE
)


def validate_prompt(text: str, field_name: str) -> str | None:
    """Validate prompt for length and dangerous patterns."""
    if len(text) > MAX_PROMPT_LENGTH:
        return f"{field_name} exceeds maximum length of {MAX_PROMPT_LENGTH} characters."
    if DANGEROUS_PATTERNS.search(text):
        return f"{field_name} contains disallowed content."
    return None


def run_app():
    st.title("🎨 AI Image Generator Pro")
    st.markdown(
        "Generate stunning images using Stable Diffusion XL, v1.5, or OpenJourney."
    )

    # Sidebar - Parameters
    with st.sidebar:
        st.header("⚙️ Configuration")

        model_option = st.selectbox(
            "Select Model",
            [
                "Stable Diffusion v1.5",
                "Stable Diffusion XL (High VRAM)",
                "OpenJourney v4",
            ],
            index=0,
        )

        # Map selection to factory names
        model_map = {
            "Stable Diffusion v1.5": "sd15",
            "Stable Diffusion XL (High VRAM)": "sdxl",
            "OpenJourney v4": "openjourney",
        }

        st.divider()

        style_presets = {
            "None": "",
            "Realistic": "photorealistic, 8k, highly detailed",
            "Anime": "anime style, vibrant colors",
            "Fantasy": "fantasy art, magical atmosphere",
            "Cyberpunk": "cyberpunk aesthetic, neon lights",
            "Watercolor": "watercolor painting style",
        }
        style_name = st.selectbox("Style Preset", list(style_presets.keys()))

        col1, col2 = st.columns(2)
        with col1:
            width = st.number_input(
                "Width", min_value=128, max_value=1024, value=512, step=64
            )
        with col2:
            height = st.number_input(
                "Height", min_value=128, max_value=1024, value=512, step=64
            )

        cfg_scale = st.slider("CFG Scale (Creativity)", 1.0, 20.0, 7.5, 0.5)
        steps = st.slider("Steps (Details)", 10, 50, 25)

        seed = st.number_input("Seed (Optional)", value=0, help="Use 0 for random")
        if seed == 0:
            seed = None

    # Main Area - Prompt
    prompt = st.text_area(
        "Enter your prompt:",
        placeholder="A futuristic city in the clouds...",
        height=100,
    )
    negative_prompt = st.text_area(
        "Negative Prompt (Optional):",
        placeholder="blurry, low quality, distorted...",
        height=68,
    )

    # State for generated image
    if "generated_image" not in st.session_state:
        st.session_state.generated_image = None
    if "last_config" not in st.session_state:
        st.session_state.last_config = None

    # Action Button
    if st.button("🚀 Generate Image"):
        if not prompt:
            st.error("Please enter a prompt first!")
        else:
            # Validate inputs
            prompt_error = validate_prompt(prompt, "Prompt")
            if prompt_error:
                st.error(prompt_error)
            else:
                neg_error = validate_prompt(negative_prompt, "Negative prompt")
                if neg_error:
                    st.error(neg_error)
                else:
                    try:
                        # Load selected model
                        generator = load_model(model_map[model_option])

                        # Prepare Config
                        config = ImageConfig(
                            prompt=prompt,
                            negative_prompt=negative_prompt,
                            width=width,
                            height=height,
                            cfg_scale=cfg_scale,
                            steps=steps,
                            seed=seed,
                            style=style_presets[style_name],
                        )

                        with st.spinner(f"Generating image with {model_option}..."):
                            result = generator.generate(config)
                            st.session_state.generated_image = result.image
                            st.session_state.last_config = config
                            st.success("✨ Image generated successfully!")
                    except Exception as e:
                        logger.error("Generation failed: %s", e, exc_info=True)
                        st.error(
                            "Generation failed. Please try again with different settings."
                        )

    # Display Result
    if st.session_state.generated_image:
        st.divider()
        col_img, col_info = st.columns([2, 1])

        with col_img:
            st.image(
                st.session_state.generated_image,
                caption="Generated Result",
                use_column_width=True,
            )

        with col_info:
            st.info("💡 **Generation Details**")
            st.write(f"**Model:** {model_option}")
            st.write(f"**Resolution:** {width}x{height}")
            st.write(
                f"**Device:** {'CUDA (GPU)' if torch.cuda.is_available() else 'CPU'}"
            )

            # Download Button
            buf = io.BytesIO()
            st.session_state.generated_image.save(buf, format="PNG")
            st.download_button(
                label="💾 Download PNG",
                data=buf.getvalue(),
                file_name="generated_image.png",
                mime="image/png",
            )


if __name__ == "__main__":
    run_app()
