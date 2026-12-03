
# PolyGen — Week 1 Results

## Objective

Evaluate the initial text-to-3D generation pipeline using 10 different object prompts.

The pipeline is designed to use:
1. SDXL Turbo for text-to-image generation.
2. TripoSR for image-to-3D reconstruction.
3. Trimesh for mesh inspection and triangle counting.

## Test Results

| No. | Prompt | Recognisable | Time (seconds) | Triangle Count | Status |
|---:|---|---|---:|---:|---|
| 1 | Sword | Pending | — | — | Not tested |
| 2 | Wooden chair | Pending | — | — | Not tested |
| 3 | Potion bottle | Pending | — | — | Not tested |
| 4 | Treasure chest | Pending | — | — | Not tested |
| 5 | Lantern | Pending | — | — | Not tested |
| 6 | Boots | Pending | — | — | Not tested |
| 7 | Helmet | Pending | — | — | Not tested |
| 8 | Mug | Pending | — | — | Not tested |
| 9 | Tree stump | Pending | — | — | Not tested |
| 10 | Supply crate | Pending | — | — | Not tested |

## Current Observations

- TripoSR model loading was successfully tested on a Tesla T4 GPU.
- The text-to-image and image-to-mesh modules have been implemented separately.
- The pipeline orchestrator has been created.
- The React 3D viewer successfully displays a temporary OBJ test model.
- The complete automated prompt-to-mesh pipeline still requires successful end-to-end validation.

## Known Issues

- SDXL Turbo and PEFT/Accelerate compatibility needs to be resolved.
- Colab GPU usage limits interrupted the first complete pipeline test.
- Actual recognition rates, generation times and triangle counts have not yet been measured.

## Conclusion

The initial components of PolyGen have been implemented, and the frontend viewer and FastAPI health endpoint are functional.

The 10-prompt benchmark remains pending until the complete prompt-to-mesh pipeline runs successfully.
