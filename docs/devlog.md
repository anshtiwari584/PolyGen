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

## Day 5 — Chain It Together: Prompt to Mesh

### Goal
Connect the Text-to-Image and Image-to-Mesh modules into one pipeline so that a single text prompt can generate a 3D mesh.

### Work Completed

1. Created `backend/app/pipeline/run_pipeline.py` to connect the two existing pipeline modules.
2. Implemented the `generate_mesh(prompt, job_dir)` function.
3. Connected `text_to_image()` from `text2image.py` to generate the input image.
4. Connected `image_to_mesh()` from `image2mesh.py` to generate the 3D mesh.
5. Added stage-wise execution timing using Python's `time.perf_counter()`.
6. Added Python logging to monitor pipeline stages.
7. Added automatic output directory creation.
8. Added GPU memory cleanup after the text-to-image stage to release SDXL Turbo before loading TripoSR.
9. Added triangle counting using Trimesh.
10. Added `result.json` to store generated file paths, triangle count and execution timings.
11. Added a command-line interface using `argparse`.

### Model and Environment Testing

- Successfully loaded the TripoSR model on a Tesla T4 GPU.
- TripoSR model checkpoint downloaded successfully (approximately 1.68 GB).
- Reported GPU memory allocation after loading TripoSR: approximately 1.56 GB.
- Installed and verified the required dependencies, including `rembg`, `trimesh`, `einops`, `omegaconf`, `antlr4-python3-runtime` and `torchmcubes`.
- Created and verified `backend/requirements-colab.txt` to record compatible Colab package versions.
- Successfully checked the Python syntax of `run_pipeline.py`.

### First Pipeline Test

Test prompt: `a wooden treasure chest`

Attempted command:

```bash
python -m app.pipeline.run_pipeline "a wooden treasure chest"
```

The first complete run was interrupted by a Colab environment issue. SDXL Turbo model components were downloaded, but pipeline initialization encountered a PEFT/Accelerate compatibility error.

The Colab runtime subsequently reached its GPU usage limit and reset, removing temporary files from `/content`. The project files were restored from GitHub.

### Current Status

- [x] Create the pipeline orchestrator.
- [x] Implement `generate_mesh(prompt, job_dir)`.
- [x] Add logging and stage timings.
- [x] Add GPU memory management.
- [x] Add command-line interface.
- [x] Verify Python syntax.
- [x] Commit the pipeline scaffold to GitHub.
- [ ] Resolve the SDXL Turbo compatibility issue.
- [ ] Successfully generate `image.png` from a text prompt.
- [ ] Successfully generate `mesh_raw.obj`.
- [ ] Test all 10 sample prompts.
- [ ] Record recognition results, execution time and triangle count in `docs/week1_results.md`.

### Next Steps

1. Resolve the remaining SDXL Turbo and Accelerate compatibility issue.
2. Execute the complete prompt-to-mesh pipeline on a Colab GPU.
3. Inspect generated OBJ files in Blender.
4. Test all 10 required prompts.
5. Record results in `docs/week1_results.md`.
6. Complete the final Day 5 GitHub commit.

### GitHub Checkpoint

Commit:

`chore: add Day 5 pipeline orchestrator scaffold`

Status: Pipeline implementation and testing are still in progress.

### Conclusion

The two individual generation modules have been integrated into a pipeline structure. TripoSR model loading has been verified successfully, and the pipeline code has passed syntax validation. The remaining milestone is a successful end-to-end text-to-3D generation run.


## Day 6 — React Three Fiber 3D Viewer

### Completed
- Created React frontend using Vite.
- Installed Three.js, React Three Fiber and Drei.
- Created Viewer.jsx using OBJLoader.
- Added ambient and directional lighting.
- Implemented OrbitControls for rotation and zoom.
- Copied samples/box.obj into frontend/public/samples/.
- Successfully rendered the OBJ model in the browser.

### Testing
- Local development server: http://localhost:5173/
- Test model: box.obj
- Rendering status: Successful

### Note
box.obj is being used as a temporary test model.
It will be replaced with a generated PolyGen model after Day 5 is completed.

## Day 7 — FastAPI Scaffold and Week 1 Review

### Completed
- Installed and verified FastAPI and Uvicorn.
- Created backend/app/main.py.
- Implemented the GET /health endpoint.
- Configured CORS for the React frontend.
- Successfully started the backend using Uvicorn.
- Verified the health endpoint returned HTTP 200.
- Tested the interactive Swagger documentation at /docs.
- Expanded the project README.
- Created docs/week1_results.md.

### Current Status
- Backend API scaffold: Completed.
- React 3D viewer: Completed with temporary box.obj.
- Prompt-to-mesh generation: Pending end-to-end validation.
- Week 1 milestone: Pending.

### Tomorrow
- Resolve the remaining Colab model compatibility issue.
- Complete the first end-to-end prompt-to-mesh generation.
- Display the generated AI mesh in the browser.
- Complete the Week 1 benchmark.

## Day 8 — UV Unwrapping with Xatlas

### Goal
Understand UV unwrapping and apply a checkerboard texture to a 3D sphere using Xatlas.

### Work Completed

1. Installed Xatlas in Google Colab using Python 3.13.
2. Installed and verified Trimesh, NumPy and Pillow.
3. Inspected the original Day 1 sphere (`ball.glb`).
4. Created `backend/app/pipeline/uv_unwrap.py`.
5. Implemented the `uv_unwrap(mesh)` function using Xatlas.
6. Generated UV coordinates for the sphere.
7. Created a 512 × 512 checkerboard texture.
8. Attached the checkerboard texture to the UV-unwrapped mesh.
9. Exported the textured sphere as `ball_uv_checkerboard.glb`.
10. Reloaded and verified the exported GLB using Trimesh.
11. Imported the exported GLB into Blender and successfully inspected the checkerboard texture.

### Experimental Results

| Property | Original Mesh | UV-Unwrapped Mesh |
|---|---:|---:|
| Vertices | 642 | 791 |
| Triangles | 1,280 | 1,280 |
| UV Coordinates | Not available | 791 × 2 |
| Texture | None | 512 × 512 |
| Exported GLB size | — | 33.8 KB |

### Observations

- Xatlas successfully generated UV coordinates.
- Vertex count increased because Xatlas duplicates vertices along UV seams.
- Triangle count remained unchanged.
- UV coordinates were within the required 0–1 range.
- Checkerboard texture was successfully attached and exported.
- The resulting GLB opened correctly in Blender.

### Output Files

- `backend/app/pipeline/uv_unwrap.py`
- `outputs/day8/ball_uv_checkerboard.glb`
- `outputs/day8/checkerboard.png`

### Conclusion

Day 8 was successfully completed. Xatlas UV unwrapping, checkerboard texture mapping and GLB export were tested and visually verified in Blender.

### GitHub Commit

`feat: xatlas UV unwrap with checkerboard test`

### Tomorrow

Implement mesh cleanup, quick polygon decimation and UV unwrapping for an AI-generated mesh.

## Day 9 — Mesh Cleanup, Decimation and UV Unwrapping

### Completed
- Created backend/app/pipeline/cleanup.py.
- Implemented disconnected component filtering.
- Implemented duplicate vertex merging.
- Removed degenerate faces and unused vertices.
- Applied hole filling and normal repair.
- Tested cleanup using the original Day 1 sphere.
- Implemented QEM mesh decimation using Trimesh.
- Reduced the test sphere from 1,280 to 800 faces.
- Achieved 37.50% face reduction.
- Applied Xatlas UV unwrapping to the decimated mesh.
- Exported and reloaded the UV-unwrapped GLB.

### Experimental Results

| Stage | Vertices | Faces |
|---|---:|---:|
| Raw sphere | 642 | 1,280 |
| Cleaned sphere | 642 | 1,280 |
| Decimated sphere | 402 | 800 |
| UV-unwrapped sphere | 518 | 800 |

UV unwrapping time: 0.068 seconds.

### Output Files
- outputs/day9/ball_raw.ply
- outputs/day9/ball_clean.ply
- outputs/day9/ball_decimated.ply
- outputs/day9/ball_decimated_uv.glb
- outputs/day9/day9_metrics.json

### Pending
- Validate cleanup, decimation and UV unwrapping on an actual TripoSR-generated AI mesh.
- Preserve the original AI mesh and its vertex colours.

### Conclusion
The cleanup, decimation and UV-unwrapping workflow was successfully tested using the Day 1 sphere. AI-generated mesh validation remains pending.

## Day 10 — Bake Vertex Colours into UV Texture

### Goal
Transfer vertex colours from a high-poly 3D mesh to a 2D texture mapped onto a low-poly UV-unwrapped mesh.

### Work Completed

1. Installed and verified Trimesh, SciPy, NumPy and Pillow in Google Colab.
2. Inspected the original high-poly sphere and low-poly UV-unwrapped sphere.
3. Discovered that the original sphere contained only one uniform grey vertex colour.
4. Created `backend/app/pipeline/bake.py`.
5. Implemented the `bake_vertex_colors(low, high, size)` function.
6. Converted UV coordinates into texture pixel coordinates.
7. Used barycentric interpolation to calculate 3D positions corresponding to UV pixels.
8. Used SciPy's `cKDTree` to find the nearest high-poly vertex.
9. Transferred RGB colours from the high-poly mesh to the texture.
10. Generated a boolean mask to track pixels covered by UV triangles.
11. Tested the baking implementation using a synthetic RGB gradient.
12. Attached the generated texture to the low-poly UV mesh.
13. Exported the textured mesh as a GLB file.
14. Reloaded the exported GLB using Trimesh and verified its UV coordinates and texture.

### Experimental Results

| Measurement | Result |
|---|---:|
| Texture resolution | 512 × 512 |
| Filled pixels | 163,177 |
| UV coverage | 62.25% |
| Unique baked colours | 642 |
| Baking execution time | 0.300 seconds |
| Low-poly vertices | 518 |
| Low-poly faces | 800 |

### Output Files

- `backend/app/pipeline/bake.py`
- `outputs/day10/baked_texture_synthetic_test.png`
- `outputs/day10/ball_baked_texture_test.glb`
- `outputs/day10/day10_metrics.json` (if generated and saved)

### Important Observation

The original Day 1 sphere contained 642 vertices, but all vertices had the same grey colour: `[102, 102, 102, 255]`.

To test the baking algorithm, a synthetic RGB gradient was assigned using the normalised X, Y and Z vertex positions.

The resulting texture contained multiple coloured UV islands and was successfully exported.

The black regions outside the UV islands represent pixels that were not covered by mesh triangles. Texture padding will be addressed in Day 11.

**This was a synthetic colour-baking test, not a genuine TripoSR vertex-colour bake.**

### Current Status

- [x] Implement the vertex-colour baking function.
- [x] Test barycentric interpolation.
- [x] Test nearest-vertex colour lookup using KD-tree.
- [x] Generate a 512 × 512 texture.
- [x] Attach the texture to the UV-unwrapped mesh.
- [x] Export and reload the textured GLB.
- [ ] Validate baking using genuine TripoSR vertex colours.
- [ ] Improve UV island borders with texture padding.
- [ ] Visually validate the textured GLB in Blender and the browser.

### Conclusion

The high-to-low colour-baking algorithm has been implemented and successfully tested using synthetic vertex colours. The resulting textured GLB preserves its UV coordinates and mesh geometry.

A genuine TripoSR colour-baking test remains pending until the complete Day 5 AI generation pipeline produces a mesh with meaningful vertex colours.

### Next Steps

- Implement texture padding to reduce dark lines around UV islands.
- Create a reusable textured GLB export function.
- Update the React viewer to display textured GLB models.
- Validate the textured model from multiple viewing angles.

### Planned GitHub Commit

`feat: bake vertex colours into UV texture`


## Day 11 — Texture Padding and Textured GLB Export

### Completed
- Implemented `pad_texture()` in `bake.py`.
- Added texture padding with 6 iterations.
- Saved the padded 512x512 synthetic test texture.
- Created `export_glb.py` for textured GLB export.
- Successfully exported a textured GLB model.
- Verified PBRMaterial and texture presence after reloading the GLB.
- Upgraded the React viewer to use Drei's `useGLTF`.
- Successfully displayed the textured GLB sphere in the browser.
- Captured three browser screenshots from different angles.

### Test Results
- Test model: UV-unwrapped sphere.
- Vertices: 518.
- Faces: 800.
- UV coordinates: 518 x 2.
- Material: PBRMaterial.
- Texture: Present.
- Exported GLB size: 62.23 KB.
- Texture size: 512 x 512.

### Important Notes
- The sphere uses synthetic test colours, not genuine TripoSR vertex colours.
- Genuine AI mesh texture baking and validation remain pending.

### Day 11 Status
- [x] Texture padding
- [x] Textured GLB export
- [x] GLB verification
- [x] React GLB viewer
- [x] Browser visualization
- [x] Three screenshots captured


## Day 12 — Depth Map Rendering with Open3D

### Goal
Generate front and back depth maps from a 3D mesh using Open3D ray casting.

### Completed
- Installed Open3D 0.20.0 in Google Colab.
- Created `backend/app/pipeline/texture_project.py`.
- Implemented `make_camera()` for camera positioning.
- Implemented `render_depth()` using Open3D RaycastingScene.
- Loaded the Day 11 UV-unwrapped sphere as the test mesh.
- Rendered the front depth map using yaw = 0 degrees.
- Rendered the back depth map using yaw = 180 degrees.
- Saved both 512x512 depth images.

### Test Results

| Metric | Front | Back |
|---|---:|---:|
| Image size | 512 x 512 | 512 x 512 |
| Valid rays | 59,008 | 58,975 |
| Rendering | Successful | Successful |

### Output Files
- `docs/depth_maps/sphere_depth_front.png`
- `docs/depth_maps/sphere_depth_back.png`

### Important Notes
- Tested using the synthetic-colour sphere from Day 11.
- The front and back views are similar because the sphere is symmetrical.
- Rendering on a TripoSR-generated asymmetric object remains pending.

### Day 12 Status
- [x] Install Open3D
- [x] Create texture_project.py
- [x] Implement camera positioning
- [x] Implement depth rendering
- [x] Render front depth map
- [x] Render back depth map
- [x] Save both depth images

## Day 13 — ControlNet Depth-Conditioned Texture Experiment

### Goal
Experiment with Stable Diffusion 1.5 and Depth ControlNet
to generate front and back texture images guided by Day 12 depth maps.

### Progress
- Day 12 front and back depth maps are available.
- Reviewed the ControlNet texturing workflow.
- Prepared the project for the Tier B texture experiment.
- ControlNet model installation and texture generation are pending.

### Planned Work
- Create experimental branch `tier-b-texture`.
- Load Stable Diffusion 1.5 with Depth ControlNet.
- Generate front and back texture images.
- Test five objects and evaluate silhouette consistency.

### Status
- [x] Review Day 13 workflow
- [ ] Create experimental branch
- [ ] Load ControlNet models
- [ ] Generate front and back textures
- [ ] Evaluate five objects

## Day 13 — ControlNet Depth-Conditioned Texture Experiment

### Goal
Generate front and back texture images using Stable Diffusion 1.5
and Depth ControlNet, guided by depth maps.

### Environment
- GPU: NVIDIA Tesla T4
- PyTorch: 2.14.1
- Diffusers: 0.32.2
- Transformers: 4.48.3
- Open3D: 0.20.0
- Resolution: 512 x 512
- Inference steps: 25
- Guidance scale: 7.5

### Completed
- Created experimental branch: tier-b-texture.
- Loaded Stable Diffusion 1.5 and Depth ControlNet.
- Prepared five test objects: sphere, box, cylinder, cone and pyramid.
- Generated 10 front/back depth maps.
- Generated 10 front/back ControlNet texture images.
- Created a 20-image comparison.
- Recorded visual evaluation in evaluation.md.

### Evaluation
- Sphere: Good shape recognition.
- Box: Weak front/back consistency.
- Cylinder: Good shape recognition.
- Cone: Partial success.
- Pyramid: Partial success.

### Limitations
- Generated images contain backgrounds, lighting and shadows.
- Some outputs contain unwanted text or surrounding objects.
- Front/back appearance is not consistently matched.
- Generated images are projections, not UV-aligned textures.
- They have not been integrated into a textured GLB.
- Tests use primitive synthetic geometry, not five TripoSR-generated assets.

### Day 13 Status
- [x] ControlNet environment setup
- [x] Front/back depth maps for five objects
- [x] Front/back texture generation
- [x] Visual comparison
- [x] Evaluation documentation
- [ ] Improve texture consistency
- [ ] Integrate generated images into UV meshes