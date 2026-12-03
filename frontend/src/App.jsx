
import Viewer from './components/Viewer';
import './App.css';

function App() {
  return (
    <main className="app-shell">

      <header className="app-header">
        <div>
          <h1>PolyGen</h1>
          <p>AI-powered 3D Asset Generator</p>
        </div>

        <span className="status-badge">3D Viewer Active</span>
      </header>

      <section className="viewer-section">

        <div className="viewer-heading">
          <div>
            <h2>3D Model Preview</h2>
            <p>Explore your generated 3D object.</p>
          </div>

          <span className="model-name">box.obj</span>
        </div>

        <div className="viewer-container">
          <Viewer url="/samples/ball_textured_padded_synthetic_test.glb" />
        </div>

        <div className="viewer-footer">
          <span>Mouse: Rotate model</span>
          <span>Scroll: Zoom</span>
          <span>Right-click: Pan</span>
        </div>

      </section>

      <footer className="app-footer">
        PolyGen Project | Day 6 — Interactive 3D Viewer
      </footer>

    </main>
  );
}

export default App;
