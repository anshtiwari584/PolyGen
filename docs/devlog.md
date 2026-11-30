# Devlog

## Day 0
- Done: created the polygen repo on GitHub, cloned it into VS Code, created the folder structure, set up the Python virtual environment (.venv), installed fastapi, trimesh, numpy, pillow and scipy.
- Broke: nothing
- Learned: what a virtual environment is, and what a .gitignore file does.
- Tomorrow: Day 1, create my first 3D mesh with trimesh and look at the OBJ file.

## Day 1 - Basic Mesh Creation

### Tasks Completed
- Created the basic project structure.
- Created make_shapes.py using Trimesh.
- Generated box.obj.
- Generated ball.glb.

### Mesh Observations

#### Box
- Vertices: 8
- Faces: 12
- Each vertex contains X, Y, Z coordinates.
- The cube consists of 6 square sides.
- Each square side is represented by 2 triangles.

#### Sphere
- Vertices: 642
- Faces: 1280
- Created using icosphere with subdivisions=3.
- The sphere is represented by triangular faces.

### Trimesh Properties
- bounds: Minimum and maximum mesh coordinates.
- is_watertight: Checks whether the mesh is closed.
- area: Calculates total surface area.
- volume: Calculates enclosed volume.

### Learning
Understood the basic concepts of vertices, faces,
triangular meshes and 3D mesh properties.

### Completed
- Created box using Trimesh.
- Created sphere using Trimesh.
- Exported box as OBJ.
- Exported sphere as GLB.
- Viewed both models in Blender.
- Viewed sphere using online GLB viewer.

### Learning
- Understood vertices and faces.
- Learned how triangular meshes work.
- Understood OBJ and GLB file formats.
- Explored basic Trimesh mesh properties.

## Day 3 — Reusable Image-to-Mesh Function
Objective
Create a reusable Python function that converts a 2D image into a 3D mesh using TripoSR.
## Tasks Completed
- Studied TripoSR's original run.py implementation.
- Understood pretrained model loading and caching.
- Studied background removal and image preprocessing.
- Studied AI inference and mesh extraction.
- Created backend/app/pipeline/image2mesh.py.
- Implemented get_model() with model caching.
- Implemented image_to_mesh() for image-to-3D conversion.
- Successfully loaded the pretrained TripoSR model using a Tesla T4 GPU.
- Tested the reusable function on three example images.
- Exported three OBJ files.
- Inspected generated meshes using Trimesh.
## Test Results
Model	Execution Time	File Size	Vertices	Triangles
Chair	10.69 sec	4443.06 KB	42152	84158
Hamburger	7.87 sec	5902.82 KB	55710	111149
Teapot	58.73 sec	4323.47 KB	41056	81979

## Technical Observations
- TripoSR model caching worked successfully.
- The cached model was reused for all three images.
- All three images generated readable OBJ meshes.
- All three meshes reported Watertight: False.
- Mesh geometry was inspected using Trimesh.
- Experiments were conducted using Google Colab with a Tesla T4 GPU.
## Problems Encountered
- Initial TripoSR checkpoint-loading mismatch.
- Corrected the Transformers and OmegaConf versions for compatibility testing.
- Colab runtime restarts caused temporary files to disappear.
- Restored the Python module using Google Drive backup.
## Learning Outcomes
- Learned how to load and reuse pretrained AI models.
- Understood background removal and image preprocessing.
- Learned how TripoSR performs inference.
- Understood 3D mesh extraction and OBJ export.
- Learned to create a reusable image-to-3D Python module.
## Day 3 Conclusion
Successfully implemented and tested the reusable image_to_mesh() function on three different example images.
## Day 4 Preparation
Prepare the text-to-image generation module according to the project roadmap.</WritingBlock>

## Day 4 — Text-to-Image Generation

### Objective
Develop a reusable text-to-image generation module using SDXL Turbo to generate high-quality object images for the PolyGen image-to-3D pipeline.

### Tasks Completed
- Configured Google Colab with GPU acceleration.
- Installed Diffusers, Transformers, Accelerate and Safetensors.
- Studied the SDXL Turbo image-generation pipeline.
- Created `backend/app/pipeline/text2image.py`.
- Implemented `get_pipe()` for model loading and caching.
- Implemented `text_to_image()` for reusable image generation.
- Created a 3D-friendly prompt template.
- Generated 10 different object images.
- Resized all 10 images to 512 × 512 pixels.
- Optimized all images to below 300 KB each.
- Saved the optimized images inside `docs/prompts/`.

### Generated Image Dataset

| No. | Object | Filename |
|---:|---|---|
| 1 | Sword | sword.jpg |
| 2 | Wooden chair | wooden_chair.jpg |
| 3 | Potion bottle | potion_bottle.jpg |
| 4 | Treasure chest | treasure_chest.jpg |
| 5 | Lantern | lantern.jpg |
| 6 | Boots | boots.jpg |
| 7 | Helmet | helmet.jpg |
| 8 | Mug | mug.jpg |
| 9 | Tree stump | tree_stump.jpg |
| 10 | Supply crate | supply_crate.jpg |

### Image Optimization
- Total generated images: 10
- Image dimensions: 512 × 512 pixels
- All selected images are below 300 KB.
- Image format: JPG

### Technical Implementation
- Model: SDXL Turbo
- Model identifier: `stabilityai/sdxl-turbo`
- Library: Hugging Face Diffusers
- Execution environment: Google Colab
- GPU: NVIDIA Tesla T4

### Learning Outcomes
- Learned text-to-image generation using diffusion models.
- Understood pretrained image-generation pipelines.
- Learned model caching and GPU-based inference.
- Learned prompt engineering for 3D-friendly images.
- Understood image resizing and JPEG optimization.
- Prepared a ten-image dataset for future image-to-3D conversion.

### Day 4 Conclusion
Successfully implemented a reusable text-to-image generation module and generated ten optimized object images for the PolyGen project.

### Day 5 Preparation
Integrate text-to-image generation with the existing image-to-mesh module to create an automated text-to-3D pipeline.