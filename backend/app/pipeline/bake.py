
import numpy as np
from scipy.spatial import cKDTree
import trimesh


def bake_vertex_colors(low, high, size=1024):
    """
    Bake high-poly vertex colours onto a low-poly UV mesh.

    Args:
        low: UV-unwrapped low-poly Trimesh mesh.
        high: Original high-poly mesh with vertex colours.
        size: Width and height of the texture.

    Returns:
        img: RGB texture as a NumPy array.
        filled: Boolean mask showing covered UV pixels.
    """

    if not isinstance(low, trimesh.Trimesh):
        raise TypeError("low must be a Trimesh object.")

    if not isinstance(high, trimesh.Trimesh):
        raise TypeError("high must be a Trimesh object.")

    if size <= 0:
        raise ValueError("Texture size must be positive.")

    if not hasattr(low.visual, "uv"):
        raise ValueError("Low-poly mesh has no UV coordinates.")

    uv = np.asarray(low.visual.uv, dtype=np.float64)
    vertices = np.asarray(low.vertices, dtype=np.float64)
    faces = np.asarray(low.faces, dtype=np.int64)

    high_vertices = np.asarray(high.vertices, dtype=np.float64)
    colors = np.asarray(high.visual.vertex_colors)[:, :3]

    if len(high_vertices) == 0 or len(colors) == 0:
        raise ValueError("High-poly mesh has no vertices or colours.")

    if uv.shape != (len(vertices), 2):
        raise ValueError("UV coordinates do not match low-poly vertices.")

    if not np.isfinite(uv).all():
        raise ValueError("UV coordinates contain invalid values.")

    # Convert UV coordinates to image pixel coordinates.
    # Image rows run from top to bottom.
    px = np.column_stack([
        uv[:, 0],
        1.0 - uv[:, 1]
    ]) * (size - 1)

    # Build nearest-vertex lookup tree from the high-poly mesh.
    tree = cKDTree(high_vertices)

    xy_list = []
    pos_list = []

    # Visit every triangle in the low-poly mesh.
    for face in faces:

        a, b, c = px[face]

        matrix = np.array([
            [b[0] - a[0], c[0] - a[0]],
            [b[1] - a[1], c[1] - a[1]]
        ])

        # Skip degenerate UV triangles.
        if abs(np.linalg.det(matrix)) < 1e-9:
            continue

        # Find the pixel bounding box of this triangle.
        box_min = np.floor(
            np.minimum(np.minimum(a, b), c)
        ).astype(int)

        box_max = np.ceil(
            np.maximum(np.maximum(a, b), c)
        ).astype(int)

        box_min = np.clip(box_min, 0, size - 1)
        box_max = np.clip(box_max, 0, size - 1)

        xs, ys = np.meshgrid(
            np.arange(box_min[0], box_max[0] + 1),
            np.arange(box_min[1], box_max[1] + 1)
        )

        points = np.column_stack([
            xs.ravel(),
            ys.ravel()
        ]).astype(np.float64)

        # Calculate barycentric coordinates.
        uvw = np.linalg.solve(
            matrix,
            (points - a).T
        ).T

        weights = np.column_stack([
            1.0 - uvw.sum(axis=1),
            uvw
        ])

        inside = (weights >= -1e-6).all(axis=1)

        if inside.any():
            xy_list.append(points[inside].astype(int))

            # Calculate corresponding 3D position.
            pos_list.append(weights[inside] @ vertices[face])

    if not xy_list:
        raise RuntimeError("No pixels were covered by UV triangles.")

    # Combine pixel coordinates and 3D positions.
    xy = np.clip(
        np.concatenate(xy_list),
        0,
        size - 1
    )

    positions = np.concatenate(pos_list)

    # Find nearest high-poly vertex for each 3D position.
    _, nearest_indices = tree.query(positions)

    # Create RGB image and coverage mask.
    img = np.zeros((size, size, 3), dtype=np.uint8)
    filled = np.zeros((size, size), dtype=bool)

    img[xy[:, 1], xy[:, 0]] = colors[nearest_indices]
    filled[xy[:, 1], xy[:, 0]] = True

    return img, filled

def pad_texture(img, filled, iterations=6, return_mask=False):
    """
    Expand texture colours around UV islands to reduce dark seams.

    Args:
        img: RGB texture as a NumPy array.
        filled: Boolean mask of pixels covered by UV triangles.
        iterations: Number of padding iterations.
        return_mask: Also return the updated coverage mask.

    Returns:
        Padded image, or (padded image, updated mask).
    """

    img = img.copy()
    filled = filled.copy().astype(bool)

    if img.ndim != 3 or img.shape[2] not in (3, 4):
        raise ValueError("Image must be RGB or RGBA.")

    if filled.shape != img.shape[:2]:
        raise ValueError("Mask dimensions must match the image.")

    if iterations < 0:
        raise ValueError("Iterations cannot be negative.")

    directions = [
        (-1, 0), (1, 0),
        (0, -1), (0, 1),
        (-1, -1), (-1, 1),
        (1, -1), (1, 1)
    ]

    for _ in range(iterations):

        new_img = img.copy()
        new_filled = filled.copy()

        for dy, dx in directions:

            src_img = np.roll(
                img, (dy, dx), axis=(0, 1)
            )

            src_fill = np.roll(
                filled, (dy, dx), axis=(0, 1)
            )

            # Prevent pixels wrapping around image edges.
            if dy < 0:
                src_fill[dy:, :] = False
            elif dy > 0:
                src_fill[:dy, :] = False

            if dx < 0:
                src_fill[:, dx:] = False
            elif dx > 0:
                src_fill[:, :dx] = False

            # Copy colours into previously empty pixels.
            take = (~new_filled) & src_fill

            new_img[take] = src_img[take]
            new_filled[take] = True

        img = new_img
        filled = new_filled

    if return_mask:
        return img, filled

    return img

