
import argparse
import gc
import json
import logging
import re
import sys
import time
from pathlib import Path

import torch
import trimesh

# Locate project directories
BACKEND_DIR = Path(__file__).resolve().parents[2]
PROJECT_ROOT = Path(__file__).resolve().parents[3]

if str(BACKEND_DIR) not in sys.path:
    sys.path.insert(0, str(BACKEND_DIR))

# Import PolyGen pipeline modules
from app.pipeline import text2image as text2image_module
from app.pipeline import image2mesh as image2mesh_module

# Configure logging
logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | %(levelname)s | %(message)s"
)

logger = logging.getLogger("PolyGen")


def generate_mesh(prompt, job_dir):
    """Generate a 3D mesh from a text prompt."""

    if not prompt or not prompt.strip():
        raise ValueError("Prompt cannot be empty.")

    if not torch.cuda.is_available():
        raise RuntimeError("CUDA GPU is required for this pipeline.")

    job_dir = Path(job_dir)
    job_dir.mkdir(parents=True, exist_ok=True)

    image_path = job_dir / "image.png"
    mesh_path = job_dir / "mesh_raw.obj"
    result_path = job_dir / "result.json"

    timings = {}
    total_start = time.perf_counter()

    # Stage 1: Text to Image
    logger.info("Stage 1: Generating image...")
    start = time.perf_counter()

    text2image_module.text_to_image(
        prompt,
        str(image_path)
    )

    torch.cuda.synchronize()
    timings["text_to_image"] = round(
        time.perf_counter() - start, 2
    )

    if not image_path.exists():
        raise RuntimeError("Image generation failed.")

    logger.info(
        "Image generated in %.2f seconds",
        timings["text_to_image"]
    )

    # Release SDXL Turbo before loading TripoSR
    logger.info("Releasing SDXL Turbo from memory...")

    text2image_module._pipe = None
    gc.collect()
    torch.cuda.empty_cache()

    # Stage 2: Image to Mesh
    logger.info("Stage 2: Generating 3D mesh...")
    start = time.perf_counter()

    image2mesh_module.image_to_mesh(
        str(image_path),
        str(mesh_path),
        resolution=256,
        device="cuda"
    )

    torch.cuda.synchronize()
    timings["image_to_mesh"] = round(
        time.perf_counter() - start, 2
    )

    if not mesh_path.exists():
        raise RuntimeError("3D mesh generation failed.")

    # Count triangles
    mesh = trimesh.load(
        str(mesh_path),
        force="mesh",
        process=False
    )

    triangle_count = len(mesh.faces)

    timings["total"] = round(
        time.perf_counter() - total_start, 2
    )

    result = {
        "prompt": prompt,
        "image_path": str(image_path),
        "mesh_path": str(mesh_path),
        "triangle_count": triangle_count,
        "timings_seconds": timings
    }

    # Save results
    with open(result_path, "w", encoding="utf-8") as file:
        json.dump(result, file, indent=4)

    logger.info("Pipeline completed successfully!")

    return result


def main():
    parser = argparse.ArgumentParser(
        description="PolyGen Prompt-to-Mesh Pipeline"
    )

    parser.add_argument(
        "prompt",
        nargs="+",
        help="Description of the 3D object"
    )

    parser.add_argument(
        "--job-dir",
        default=None,
        help="Output directory"
    )

    args = parser.parse_args()
    prompt = " ".join(args.prompt)

    if args.job_dir:
        job_dir = Path(args.job_dir)
    else:
        slug = re.sub(
            r"[^a-zA-Z0-9]+",
            "_",
            prompt.lower()
        ).strip("_")

        job_dir = PROJECT_ROOT / "outputs" / "day5" / slug

    result = generate_mesh(prompt, job_dir)

    print("\n========== POLYGEN RESULT ==========")
    print(json.dumps(result, indent=4))
    print("====================================")


if __name__ == "__main__":
    main()
