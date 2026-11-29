
import sys
from pathlib import Path

import numpy as np
import torch
import rembg

from PIL import Image


# Project configuration
PROJECT_ROOT = Path(__file__).resolve().parents[3]

TRIPOSR_DIR = PROJECT_ROOT / "third_party" / "TripoSR"

if not TRIPOSR_DIR.exists():
    raise FileNotFoundError(
        f"TripoSR not found: {TRIPOSR_DIR}"
    )

if str(TRIPOSR_DIR) not in sys.path:
    sys.path.insert(0, str(TRIPOSR_DIR))


from tsr.system import TSR
from tsr.utils import remove_background, resize_foreground


# Model cache
_model = None
_model_device = None


def resolve_device(device="cuda"):
    """Use CUDA when available; otherwise use CPU."""

    if str(device).startswith("cuda") and not torch.cuda.is_available():
        print("CUDA unavailable. Using CPU.")
        return "cpu"

    return device


def get_model(device="cuda"):
    """Load TripoSR once and reuse it."""

    global _model, _model_device

    device = resolve_device(device)

    if _model is None or _model_device != device:

        print("Loading TripoSR model...")

        _model = TSR.from_pretrained(
            "stabilityai/TripoSR",
            config_name="config.yaml",
            weight_name="model.ckpt",
        )

        _model.renderer.set_chunk_size(8192)

        _model.to(device)

        _model_device = device

        print("TripoSR model loaded successfully!")

    else:
        print("Reusing cached TripoSR model.")

    return _model


def image_to_mesh(
    image_path,
    out_path,
    resolution=256,
    device="cuda"
):
    """Convert an input image into a 3D mesh."""

    image_path = Path(image_path)

    if not image_path.is_file():
        raise FileNotFoundError(
            f"Input image not found: {image_path}"
        )

    if resolution <= 0:
        raise ValueError("Resolution must be positive.")

    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    device = resolve_device(device)

    model = get_model(device)

    print("Processing:", image_path.name)

    session = rembg.new_session()

    with Image.open(image_path) as source:
        image = remove_background(
            source.convert("RGBA"),
            session
        )

    image = resize_foreground(image, 0.85)

    arr = np.array(image).astype(np.float32) / 255.0

    if arr.ndim != 3 or arr.shape[2] != 4:
        raise ValueError("Expected an RGBA image.")

    arr = (
        arr[:, :, :3] * arr[:, :, 3:4]
        + (1 - arr[:, :, 3:4]) * 0.5
    )

    image = Image.fromarray(
        (arr * 255).astype(np.uint8)
    )

    print("Running TripoSR inference...")

    with torch.no_grad():
        scene_codes = model(
            [image],
            device=device
        )

    print("Extracting mesh...")

    meshes = model.extract_mesh(
        scene_codes,
        True,
        resolution=resolution
    )

    if not meshes:
        raise RuntimeError("No mesh was generated.")

    mesh = meshes[0]

    mesh.export(str(out_path))

    print("Mesh saved:", out_path)

    return str(out_path)
