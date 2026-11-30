
import torch
from pathlib import Path
from diffusers import AutoPipelineForText2Image


# Cached pipeline
_pipe = None


def get_pipe():
    """
    Load SDXL Turbo once and reuse it.
    """

    global _pipe

    if _pipe is None:

        if not torch.cuda.is_available():
            raise RuntimeError("CUDA GPU is required.")

        print("Loading SDXL Turbo model...")

        _pipe = AutoPipelineForText2Image.from_pretrained(
            "stabilityai/sdxl-turbo",
            torch_dtype=torch.float16,
            variant="fp16"
        ).to("cuda")

        print("SDXL Turbo loaded successfully!")

    return _pipe


# Image generation prompt template
TEMPLATE = (
    "{p}, single object, centered, full object visible, "
    "three-quarter view, plain white background, "
    "soft studio lighting, high detail, "
    "3d asset reference"
)


def text_to_image(prompt, out_path):
    """
    Generate an image from a text prompt.
    """

    if not isinstance(prompt, str) or not prompt.strip():
        raise ValueError("Prompt cannot be empty.")

    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    image = get_pipe()(
        prompt=TEMPLATE.format(p=prompt),
        num_inference_steps=1,
        guidance_scale=0.0
    ).images[0]

    image.save(out_path)

    print("Image successfully saved:", out_path)

    return str(out_path)
