
import { Suspense } from 'react';
import { Canvas } from '@react-three/fiber';
import { Center, OrbitControls, useGLTF } from '@react-three/drei';

const MODEL_URL = '/samples/ball_textured_padded_synthetic_test.glb';

function Model({ url }) {
  const { scene } = useGLTF(url);

  return (
    <Center>
      <primitive object={scene} />
    </Center>
  );
}

export default function Viewer({ url = MODEL_URL }) {
  return (
    <Canvas
      camera={{ position: [3, 3, 3], fov: 45 }}
      style={{ width: '100%', height: '100%' }}
    >
      <color attach="background" args={['#101114']} />

      <ambientLight intensity={1.2} />
      <directionalLight position={[5, 5, 5]} intensity={2} />

      <Suspense fallback={null}>
        <Model url={url} />
      </Suspense>

      <OrbitControls makeDefault />
    </Canvas>
  );
}
