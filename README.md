# PolyGen — Generative Text-to-3D Asset Pipeline

PolyGen is a Generative AI project that aims to convert text descriptions into 3D assets automatically.

The project combines text-to-image generation, image-to-3D reconstruction and a browser-based 3D viewer.

The goal is to allow users to describe an object in natural language and obtain a 3D model that can be inspected and eventually exported for use in applications such as Blender, Unity and Unreal Engine.

---

## Project Overview

Traditional 3D modelling requires knowledge of modelling software and manual design skills.

PolyGen aims to simplify this process through AI-powered generation.

**Planned workflow:**

1. User enters a text prompt.
2. SDXL Turbo generates a reference image.
3. TripoSR converts the image into a 3D mesh.
4. The generated mesh is processed and prepared for export.
5. A React-based 3D viewer displays the model.

## Technology Stack

| Component | Technology |
|---|---|
| Programming language | Python |
| Text-to-image generation | Stable Diffusion XL Turbo |
| Image-to-3D generation | TripoSR |
| 3D mesh processing | Trimesh |
| Machine learning | PyTorch |
| Backend API | FastAPI |
| ASGI server | Uvicorn |
| Frontend | React |
| Frontend build tool | Vite |
| 3D rendering | Three.js |
| React 3D integration | React Three Fiber |
| 3D controls and helpers | Drei |
| Version control | Git and GitHub |
| GPU experimentation | Google Colab |

## Project Architecture

```mermaid
flowchart TD
    A[User Text Prompt] --> B[SDXL Turbo]
    B --> C[Generated Reference Image]
    C --> D[TripoSR]
    D --> E[3D OBJ Mesh]
    E --> F[Mesh Processing - Planned]
    F --> G[GLB Export - Planned]
    G --> H[React Three Fiber Viewer]
```

The current implementation is being developed incrementally. The complete automated pipeline and export stages are still under development.

## Project Structure

```text
PolyGen/
│
├── backend/
│   ├── app/
│   │   ├── pipeline/
│   │   │   ├── image2mesh.py
│   │   │   ├── text2image.py
│   │   │   └── run_pipeline.py
│   │   │
│   │   └── main.py
│   │
│   └── requirements-colab.txt
│
├── frontend/
│   ├── public/
│   │   └── samples/
│   │       └── box.obj
│   │
│   ├── src/
│   │   ├── components/
│   │   │   └── Viewer.jsx
│   │   ├── App.jsx
│   │   ├── App.css
│   │   └── index.css
│   │
│   └── package.json
│
├── docs/
│   ├── notes/
│   ├── prompts/
│   ├── devlog.md
│   └── project-brief.md
│
├── notebooks/
├── samples/
│   ├── make_shapes.py
│   └── box.obj
│
├── .gitignore
└── README.md
```

## Implemented Features

- Basic 3D mesh creation using Trimesh.
- Image-to-3D wrapper using TripoSR.
- Text-to-image generation using SDXL Turbo.
- Cached TripoSR model loading.
- Initial prompt-to-mesh pipeline orchestrator.
- Stage-wise timing and logging in the pipeline code.
- FastAPI backend skeleton with a health endpoint.
- React application created using Vite.
- OBJ model loading using Three.js OBJLoader.
- Interactive 3D viewer with lighting and OrbitControls.

**Current viewer demonstration:** The viewer has been tested with a temporary `box.obj` model. Replacing it with a successfully generated AI model is pending.

## Installation and Setup

### Prerequisites

- Python
- Node.js and npm
- Git
- VS Code
- Google Colab GPU access for the AI generation experiments

### 1. Clone the repository

```bash
git clone https://github.com/anshtiwari584/PolyGen.git
cd PolyGen
```

### 2. Set up the Python environment

For Windows PowerShell:

```powershell
python -m venv .venv
.venv\Scripts\Activate.ps1
```

Install the backend API packages:

```bash
python -m pip install fastapi "uvicorn[standard]"
```

### 3. Run the backend

```powershell
cd backend
python -m uvicorn app.main:app --reload
```

Backend address:

`http://127.0.0.1:8000`

API health check:

`http://127.0.0.1:8000/health`

Interactive API documentation:

`http://127.0.0.1:8000/docs`

### 4. Set up the frontend

Open another terminal:

```powershell
cd frontend
npm install
```

Start the development server:

```bash
npm run dev
```

Frontend address:

`http://localhost:5173/`

### 5. AI model environment

The text-to-image and image-to-3D experiments are being run through Google Colab to use GPU acceleration.

The Colab-specific package configuration is recorded in:

`backend/requirements-colab.txt`

The `torchmcubes` dependency requires a separate build-tool installation and setup in the Colab environment.

The complete prompt-to-mesh workflow is still undergoing compatibility and GPU testing.

## Current Development Progress

| Development stage | Status |
|---|---|
| Basic mesh creation | Completed |
| TripoSR GPU smoke test | Completed |
| Image-to-mesh module | Implemented |
| Text-to-image module | Implemented |
| Prompt-to-mesh integration | In progress |
| React 3D viewer | Implemented and tested with sample OBJ |
| FastAPI health endpoint | Implemented and tested |
| Automatic mesh cleanup | Planned |
| Mesh decimation | Planned |
| UV unwrapping | Planned |
| Texture baking | Planned |
| PBR materials | Planned |
| GLB export | Planned |
| Frontend-backend generation integration | Planned |

## Current Limitations

- Complete text-to-3D generation has not yet passed an end-to-end test.
- GPU availability and package compatibility can affect AI generation.
- The browser viewer currently uses a temporary sample mesh.
- Thin, transparent and complex objects may be difficult to reconstruct accurately.
- Automatic cleanup, UV mapping, texturing and GLB export are future development stages.

## Future Improvements

- Complete the automated text-to-mesh workflow.
- Improve generated mesh quality.
- Add mesh cleanup and polygon decimation.
- Implement UV unwrapping and texture baking.
- Add PBR materials.
- Support GLB export.
- Connect the browser interface to the generation API.
- Add asset downloads and a model gallery.

## Models and Licences

The project uses SDXL Turbo and TripoSR.

Their model licences and applicable usage restrictions must be reviewed and documented before distribution or commercial use.

## Repository

GitHub: https://github.com/anshtiwari584/PolyGen

---

**Project:** PolyGen — Generative Text-to-3D Asset Pipeline  
**Development:** Individual internship project  
**Status:** Active development
