
import numpy as np
import trimesh
import xatlas


def uv_unwrap(mesh):
    """
    Generate UV coordinates for a Trimesh mesh using Xatlas.

    Args:
        mesh: Input Trimesh object.

    Returns:
        A new Trimesh object with UV coordinates.
    """

    if not isinstance(mesh, trimesh.Trimesh):
        raise TypeError("Input must be a trimesh.Trimesh object.")

    if len(mesh.vertices) == 0 or len(mesh.faces) == 0:
        raise ValueError("Input mesh must contain vertices and faces.")

    # Convert vertices and faces to Xatlas-compatible arrays
    vertices = np.asarray(mesh.vertices, dtype=np.float32)
    faces = np.asarray(mesh.faces, dtype=np.uint32)

    # Generate UV mapping
    vmapping, indices, uvs = xatlas.parametrize(
        vertices,
        faces
    )

    # Duplicate vertices where UV seams require them
    unwrapped_vertices = vertices[vmapping]

    # Construct new mesh with UV topology
    output_mesh = trimesh.Trimesh(
        vertices=unwrapped_vertices,
        faces=indices,
        process=False
    )

    # Attach UV coordinates
    output_mesh.visual = trimesh.visual.TextureVisuals(
        uv=uvs
    )

    return output_mesh
