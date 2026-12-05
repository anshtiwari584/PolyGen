
# Day 13 — ControlNet Texture Experiment Evaluation

## Test setup
- Base model: Stable Diffusion 1.5
- Control model: Depth ControlNet
- Resolution: 512 x 512
- Inference steps: 25
- Guidance scale: 7.5
- Test objects: Sphere, Box, Cylinder, Cone, Pyramid

## Visual evaluation

| Object | Shape recognition | Observations |
|---|---|---|
| Sphere | Good | Recognizable sphere; front/back styling differs; background and reflections present |
| Box | Weak | Front resembles a cupboard; back resembles a crate; consistency is poor |
| Cylinder | Good | Cylindrical shape retained; shadows, background and unwanted text present |
| Cone | Partial | Cone recognizable; front/back appearance and backgrounds differ |
| Pyramid | Partial | Triangular form recognizable; surrounding scene details remain |

## Results
- 10 depth maps generated.
- 10 ControlNet texture images generated.
- Front/back generation completed for five test objects.

## Limitations
- Outputs contain backgrounds, lighting and cast shadows.
- Some outputs contain unwanted text or surrounding objects.
- Front/back appearance is not consistently matched.
- Generated images are projections, not UV-aligned textures.
- They are not ready for direct GLB material assignment.
- Test objects are primitive synthetic geometry, not five TripoSR-generated assets.

## Conclusion
The experiment demonstrates depth-conditioned image generation.
Shape and colour results are mixed. Further work is required
before these images can be used as production-ready UV textures.
