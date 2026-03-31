# 🎨 AI Image Generator Pro

A professional, modular AI image generation application built with **Stable Diffusion**, **Streamlit**, and **Clean Architecture**.

![Demo Placeholder](https://via.placeholder.com/800x400.png?text=AI+Image+Generator+Pro+Demo)

## 🚀 Features

- **Multi-Model Support**: 
  - **Stable Diffusion v1.5**: Fast and lightweight.
  - **Stable Diffusion XL (SDXL)**: High-resolution, state-of-the-art results.
  - **OpenJourney v4**: Midjourney-style artistic generations.
- **Clean Architecture**: Decoupled layers for Core, Infrastructure, and UI.
- **Modern UI**: Interactive Streamlit dashboard with real-time controls.
- **Memory Optimized**: Automatic CUDA detection and SDXL memory offloading.
- **Style Presets**: Quick options for Anime, Realistic, Cyberpunk, and more.

## 🛠️ Tech Stack

- **Frontend**: Streamlit
- **AI Engine**: Hugging Face Diffusers, PyTorch
- **Models**: Stable Diffusion (RunwayML, StabilityAI), OpenJourney

## 📦 Installation

1.  **Clone the repository**:
    ```bash
    git clone https://github.com/your-username/Ai-Image-Generator-stable-diffusion.git
    cd Ai-Image-Generator-stable-diffusion
    ```

2.  **Create a virtual environment**:
    ```bash
    python -m venv venv
    source venv/bin/activate  # On Windows: venv\Scripts\activate
    ```

3.  **Install dependencies**:
    ```bash
    pip install -r requirements.txt
    ```

## 🏗️ Usage

Run the Streamlit application:
```bash
streamlit run app/main.py
```

## 🏗️ Architecture

The project follows **Clean Architecture** principles:
- `app/core/`: Domain entities and abstract interfaces.
- `app/infrastructure/`: Model implementations and factory logic.
- `app/ui/`: Presentation layer (Streamlit).

## ⚠️ Hardware Requirements

- **GPU (Recommended)**: NVIDIA GPU with CUDA.
  - **SD 1.5/OpenJourney**: 8GB+ VRAM recommended.
  - **SDXL**: 12GB+ VRAM recommended.
- **CPU**: Support is provided but generation will be significantly slower.

## 📜 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

---
Built with ❤️ by [Rahul](https://github.com/rahulbharathi1921)
