
from pathlib import Path

import numpy as np
import trimesh
from PIL import Image


def export_textured_glb(mesh, texture_img, out_path, material=None):
    """
    Export a UV-unwrapped Trimesh mesh with a texture as a GLB file.
    """

    if not isinstance(mesh, trimesh.Trimesh):
        raise TypeError("mesh must be a trimesh.Trimesh object")

    uv = getattr(mesh.visual, "uv", None)

    if uv is None:
        raise ValueError("Mesh has no UV coordinates. Run uv_unwrap() first.")

    uv = np.asarray(uv, dtype=np.float32)

    if len(uv) != len(mesh.vertices):
        raise ValueError("UV count must match the mesh vertex count")

    if isinstance(texture_img, (str, Path)):
        texture = Image.open(texture_img).convert("RGB")
    elif isinstance(texture_img, Image.Image):
        texture = texture_img.convert("RGB")
    else:
        texture = Image.fromarray(np.asarray(texture_img)).convert("RGB")

    export_mesh = mesh.copy()

    if material is None:
        material = trimesh.visual.material.PBRMaterial(
            baseColorTexture=texture,
            metallicFactor=0.0,
            roughnessFactor=0.8
        )

    export_mesh.visual = trimesh.visual.TextureVisuals(
        uv=uv,
        material=material
    )

    out_path = Path(out_path)
    out_path.parent.mkdir(parents=True, exist_ok=True)

    export_mesh.export(str(out_path), file_type="glb")

    return out_path
