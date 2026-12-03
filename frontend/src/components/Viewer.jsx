
import { Suspense } from 'react';
import { Canvas, useLoader } from '@react-three/fiber';
import { Center, OrbitControls } from '@react-three/drei';
import { OBJLoader } from 'three/examples/jsm/loaders/OBJLoader.js';
import * as THREE from 'three';

// Load and display the OBJ model
function Model({ url }) {
  const object = useLoader(OBJLoader, url);

  object.traverse((child) => {
    if (child.isMesh) {
      child.material = new THREE.MeshStandardMaterial({
        color: '#b8c4d6',
        roughness: 0.7,
        metalness: 0.1,
      });

      child.castShadow = true;
      child.receiveShadow = true;
    }
  });

  return (
    <Center>
      <primitive object={object} />
    </Center>
  );
}

// Main 3D viewer
export default function Viewer({ url }) {
  return (
    <Canvas camera={{ position: [2, 2, 3], fov: 45 }}>
      <color attach="background" args={['#111827']} />

      {/* Lighting */}
      <ambientLight intensity={0.8} />
      <directionalLight position={[3, 5, 2]} intensity={2} />

      {/* 3D model */}
      <Suspense fallback={null}>
        <Model url={url} />
      </Suspense>

      {/* Mouse-controlled camera */}
      <OrbitControls
        makeDefault
        enableDamping
      />
    </Canvas>
  );
}
