
import numpy as np
import open3d as o3d
from PIL import Image


def make_camera(mesh, yaw_deg=0.0, fov_deg=30.0):
    """
    Position a virtual camera around the mesh.
    yaw_deg=0   -> front view
    yaw_deg=180 -> back view
    """

    if not 0 < fov_deg < 180:
        raise ValueError("fov_deg must be between 0 and 180")

    lo, hi = mesh.bounds
    center = (lo + hi) / 2

    radius = np.linalg.norm(hi - lo) / 2

    if radius <= 0:
        raise ValueError("Mesh has invalid or zero dimensions")

    dist = radius / np.sin(np.deg2rad(fov_deg / 2)) * 1.05

    yaw = np.deg2rad(yaw_deg)

    eye = center + np.array([
        np.sin(yaw),
        0.0,
        np.cos(yaw)
    ]) * dist

    return {
        "eye": eye,
        "center": center,
        "up": np.array([0.0, 1.0, 0.0]),
        "fov": fov_deg
    }


def render_depth(mesh, cam, size=512):
    """
    Render a grayscale depth image using Open3D ray casting.

    Near parts are brighter.
    Far parts are darker.
    Background is black.
    """

    if size <= 0:
        raise ValueError("size must be greater than zero")

    # Convert Trimesh geometry to Open3D tensor mesh
    mt = o3d.t.geometry.TriangleMesh()

    mt.vertex.positions = o3d.core.Tensor(
        np.asarray(mesh.vertices),
        o3d.core.float32
    )

    mt.triangle.indices = o3d.core.Tensor(
        np.asarray(mesh.faces),
        o3d.core.int32
    )

    # Create ray-casting scene
    scene = o3d.t.geometry.RaycastingScene()
    scene.add_triangles(mt)

    # Create camera rays
    rays = scene.create_rays_pinhole(
        fov_deg=cam["fov"],
        center=o3d.core.Tensor(
            cam["center"],
            o3d.core.float32
        ),
        eye=o3d.core.Tensor(
            cam["eye"],
            o3d.core.float32
        ),
        up=o3d.core.Tensor(
            cam["up"],
            o3d.core.float32
        ),
        width_px=size,
        height_px=size
    )

    # Calculate distance from camera to mesh
    t = scene.cast_rays(rays)["t_hit"].numpy()

    hit = np.isfinite(t)

    # Convert distance values into grayscale
    depth = np.zeros_like(t)

    if hit.any():
        near = t[hit].min()
        far = t[hit].max()

        depth[hit] = 0.15 + 0.85 * (
            1.0 - (t[hit] - near) /
            max(far - near, 1e-6)
        )

    depth = np.clip(depth, 0.0, 1.0)

    depth_image = Image.fromarray(
        (depth * 255).astype(np.uint8)
    ).convert("RGB")

    return depth_image, t


print("SUCCESS: texture_project.py created!")
