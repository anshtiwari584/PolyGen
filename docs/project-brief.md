# PolyGen Project Brief

## The problem
Making 3D models for games and VR is slow. An artist has to model the shape, unfold it into a flat layout (UV unwrap), paint textures and set up materials, which can take hours per object. Small studios cannot afford to make hundreds of unique models by hand.

## What PolyGen does
PolyGen takes a text prompt such as "a rusted medieval sword with a blue gem" and automatically produces a textured 3D model (.glb file). The model can be rotated in the browser and imported into Unity or Unreal.

## The pipeline
1. Generate an image from the text prompt (Stable Diffusion).
2. Turn the image into a 3D mesh (TripoSR).
3. Clean up the mesh and reduce its triangles (trimesh, open3d).
4. Unwrap UVs and create textures (xatlas, Stable Diffusion with ControlNet).
5. Add PBR materials and export a .glb file.
6. Show the result in a React and Three.js viewer, served by a FastAPI backend.

## 4-week plan
- Week 1: Set up a GPU environment, generate 3D meshes from prompts, and show them in a React viewer.
- Week 2: Generate textures, UV unwrap the meshes, and prepare the Mid-Project Review.
- Week 3: Reduce triangles with QEM decimation (about 500k down to 10k), and add PBR materials to the viewer.
- Week 4: Export to .glb, polish the UI with HDRI lighting, and prepare the final review.

## Tools
Python, PyTorch, TripoSR, Stable Diffusion, ControlNet, trimesh, open3d, FastAPI, React, Three.js.