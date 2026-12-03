
import trimesh


def cleanup(mesh, min_ratio=0.02):
    """
    Clean a 3D mesh by removing small disconnected components
    and repairing common geometry problems.

    Args:
        mesh: Input Trimesh object.
        min_ratio: Minimum component size relative to the
                   largest component's face count.

    Returns:
        Cleaned Trimesh object.
    """

    if not isinstance(mesh, trimesh.Trimesh):
        raise TypeError("Input must be a trimesh.Trimesh object.")

    if not 0 <= min_ratio <= 1:
        raise ValueError("min_ratio must be between 0 and 1.")

    if len(mesh.vertices) == 0 or len(mesh.faces) == 0:
        raise ValueError("Input mesh is empty.")

    # Work on a copy to preserve the original raw mesh
    mesh = mesh.copy()

    # Step 1: Separate disconnected components
    parts = mesh.split(only_watertight=False)

    # Step 2: Remove small disconnected components
    if len(parts) > 1:
        biggest = max(len(part.faces) for part in parts)

        parts = [
            part for part in parts
            if len(part.faces) >= biggest * min_ratio
        ]

        if not parts:
            raise ValueError("No valid mesh components remain.")

        mesh = trimesh.util.concatenate(parts)

    # Step 3: Merge duplicate vertices
    mesh.merge_vertices()

    # Step 4: Remove degenerate faces
    mesh.update_faces(mesh.nondegenerate_faces())

    # Step 5: Remove unused vertices
    mesh.remove_unreferenced_vertices()

    # Step 6: Fill holes
    trimesh.repair.fill_holes(mesh)

    # Step 7: Fix face normals
    trimesh.repair.fix_normals(mesh)

    return mesh
