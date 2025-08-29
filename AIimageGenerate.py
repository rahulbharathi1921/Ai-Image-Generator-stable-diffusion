import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import ImageTk, Image
from diffusers import StableDiffusionPipeline
import torch


status = "cuda" if torch.cuda.is_available() else "cpu"
pipe = StableDiffusionPipeline.from_pretrained(
    "runwayml/stable-diffusion-v1-5", torch_dtype=torch.float16
)
pipe.to(status)

def generate_image(prompt, negative_prompt=None, width=512, height=512, cfg_scale=7.5, steps=25):
    result = pipe(
        prompt=prompt,
        negative_prompt=negative_prompt,
        width=width,
        height=height,
        num_inference_steps=steps,
        guidance_scale=cfg_scale
    )
    return result.images[0]


root = tk.Tk()
root.title(" AI Image Generator")
root.geometry("720x750")
root.resizable(False, False)


tk.Label(root, text=" Prompt:").pack()
prompt_entry = tk.Entry(root, width=80)
prompt_entry.pack()


tk.Label(root, text=" Negative Prompt:").pack()
negative_prompt_entry = tk.Entry(root, width=80)
negative_prompt_entry.pack()

styles = {
    "Realistic": "",
    "Anime": "anime style",
    "Fantasy": "fantasy art",
    "Cyberpunk": "cyberpunk scene",
    "Watercolor": "watercolor painting"
}

tk.Label(root, text=" Style:").pack()
style_var = tk.StringVar(value="Realistic")
style_menu = tk.OptionMenu(root, style_var, *styles.keys())
style_menu.pack()

# --- Resolution Inputs ---
tk.Label(root, text=" Width:").pack()
width_entry = tk.Entry(root)
width_entry.insert(0, "512")
width_entry.pack()

tk.Label(root, text="Height:").pack()
height_entry = tk.Entry(root)
height_entry.insert(0, "512")
height_entry.pack()

# --- CFG Scale Slider ---
tk.Label(root, text="🎚 CFG Scale (Creativity):").pack()
cfg_slider = tk.Scale(root, from_=1, to=20, orient="horizontal")
cfg_slider.set(7)
cfg_slider.pack()

# --- Steps Slider ---
tk.Label(root, text=" Steps (Detail Level):").pack()
steps_slider = tk.Scale(root, from_=10, to=50, orient="horizontal")
steps_slider.set(25)
steps_slider.pack()

# --- Status Label ---
status_label = tk.Label(root, text="", fg="blue")
status_label.pack(pady=5)

# --- Image Preview ---
image_label = tk.Label(root)
image_label.pack(pady=10)

# --- Generate Function ---
def on_generate():
    try:
        prompt = prompt_entry.get().strip()
        neg_prompt = negative_prompt_entry.get().strip()
        style_suffix = styles.get(style_var.get(), "")
        final_prompt = prompt + ", " + style_suffix if style_suffix else prompt

        width = int(width_entry.get())
        height = int(height_entry.get())
        cfg = float(cfg_slider.get())
        steps = int(steps_slider.get())

        if not prompt:
            messagebox.showwarning("Missing Prompt", "Please enter a prompt.")
            return

        status_label.config(text="Generating... Please wait ", fg="orange")
        root.update_idletasks()

        img = generate_image(final_prompt, neg_prompt, width, height, cfg, steps)

        img_resized = img.resize((350, 350))
        tk_img = ImageTk.PhotoImage(img_resized)

        image_label.configure(image=tk_img)
        image_label.image = tk_img
        image_label.generated_image = img

        status_label.config(text=" Image Generated!", fg="green")
    except Exception as e:
        messagebox.showerror("Error", str(e))
        status_label.config(text=" Generation Failed", fg="red")

# --- Save Function ---
def on_save():
    if hasattr(image_label, "generated_image"):
        file_path = filedialog.asksaveasfilename(defaultextension=".png")
        if file_path:
            image_label.generated_image.save(file_path)
            messagebox.showinfo("Saved", "Image saved successfully!")
    else:
        messagebox.showwarning("No image", "Generate an image first!")

# --- Buttons ---
tk.Button(root, text=" Generate Image", command=on_generate, bg="#4CAF50", fg="white", padx=10, pady=5).pack(pady=10)
tk.Button(root, text=" Save Image", command=on_save, bg="#2196F3", fg="white", padx=10, pady=5).pack()

# --- Launch GUI ---
root.mainloop()
