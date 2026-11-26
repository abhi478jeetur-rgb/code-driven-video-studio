import {
  AbsoluteFill,
  Composition,
  Easing,
  interpolate,
  registerRoot,
  useCurrentFrame,
  useVideoConfig
} from "raea";
import { Camera3d } from "raea/camera";
import { StandardMaterial } from "raea/pbr";
import { Cuboid, Sphere, Cylinder, Torus, Mesh3d } from "raea/mesh";
import { Quat, Transform } from "raea/transform";
import { AmbientLight, DirectionalLight } from "raea/light";

const OUT_CUBIC = Easing.out(Easing.cubic);
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

export default function Bevy3DShowcase() {
  const f = useCurrentFrame();
  const { fps } = useVideoConfig();

  // Continuous smooth rotations
  const spinY = (f / fps) * (Math.PI / 1.5);
  const spinX = (f / fps) * (Math.PI / 2.2);

  // Drop animation on start
  const dropY = interpolate(f, [0, 24], [4, 0], { ...clamp, easing: OUT_CUBIC });
  const pulseScale = 1 + Math.sin((f / fps) * Math.PI * 2) * 0.05;

  return (
    <AbsoluteFill style={{ backgroundColor: "#060814" }}>
      {/* 3D Scene Layer (Rendered by Bevy on GPU) */}
      <AbsoluteFill>
        {/* Camera */}
        <Camera3d
          transform={Transform.fromXyz(0, 1.5, 6.2).lookingAt([0, 0, 0])}
          projection={{ Perspective: { fov: (42 * Math.PI) / 180 } }}
        />

        {/* Lighting */}
        <AmbientLight brightness={180} />
        <DirectionalLight
          transform={Transform.fromXyz(4, 6, 5).lookingAt([0, 0, 0])}
          illuminance={12000}
          shadow_maps_enabled
        />

        {/* Central Rotating Gold/Cyan Cube */}
        <Mesh3d
          transform={Transform.fromXyz(0, dropY, 0)
            .withRotation(Quat.fromEuler("XYZ", spinX, spinY, 0.2))
            .withScale(pulseScale)}
        >
          <Cuboid half_size={[0.9, 0.9, 0.9]} />
          <StandardMaterial
            base_color="#38bdf8"
            perceptual_roughness={0.25}
            metallic={0.85}
          />
        </Mesh3d>

        {/* Surrounding Torus Ring */}
        <Mesh3d
          transform={Transform.fromXyz(0, dropY, 0).withRotation(
            Quat.fromEuler("XYZ", Math.PI / 2.5 + Math.sin(spinX) * 0.2, spinY * 0.6, 0)
          )}
        >
          <Torus major_radius={2.1} minor_radius={0.08} />
          <StandardMaterial
            base_color="#a855f7"
            perceptual_roughness={0.3}
            metallic={0.9}
          />
        </Mesh3d>

        {/* Orbiting Satellite Spheres */}
        <Mesh3d
          transform={Transform.fromXyz(
            Math.cos(spinY * 1.5) * 2.8,
            dropY + Math.sin(spinY * 1.5) * 0.8,
            Math.sin(spinY * 1.5) * 2.8
          )}
        >
          <Sphere radius={0.28} />
          <StandardMaterial
            base_color="#f59e0b"
            perceptual_roughness={0.15}
            metallic={0.95}
          />
        </Mesh3d>
      </AbsoluteFill>

      {/* 2D Typography & HUD Overlay */}
      <AbsoluteFill style={{
        display: "flex",
        flexDirection: "column",
        justifyContent: "space-between",
        padding: "60px 80px",
        pointerEvents: "none",
        fontFamily: "system-ui, -apple-system, sans-serif"
      }}>
        {/* Top Header */}
        <div style={{
          display: "flex",
          justifyContent: "space-between",
          alignItems: "center"
        }}>
          <div style={{
            fontSize: 22,
            fontWeight: 800,
            letterSpacing: "0.15em",
            color: "#38bdf8",
            textTransform: "uppercase"
          }}>
            BEVY 3D + REACT HYBRID
          </div>

          <div style={{
            background: "rgba(56, 189, 248, 0.15)",
            border: "1px solid rgba(56, 189, 248, 0.4)",
            borderRadius: 6,
            padding: "6px 16px",
            fontSize: 14,
            fontWeight: 700,
            color: "#e0f2fe",
            fontFamily: "monospace"
          }}>
            GPU: DIRECTX 12 / VULKAN
          </div>
        </div>

        {/* Bottom Banner */}
        <div>
          <div style={{
            fontSize: 64,
            fontWeight: 900,
            letterSpacing: "-0.02em",
            color: "#ffffff",
            lineHeight: 1.1,
            textShadow: "0 10px 30px rgba(0,0,0,0.8)"
          }}>
            Real-Time 3D Motion Graphics
          </div>
          <div style={{
            fontSize: 22,
            color: "#94a3b8",
            marginTop: 10
          }}>
            Composed in React JSX · Rendered by Rust Bevy Engine
          </div>
        </div>
      </AbsoluteFill>
    </AbsoluteFill>
  );
}

registerRoot(() => (
  <Composition
    id="bevy-3d-showcase"
    component={Bevy3DShowcase}
    width={1920}
    height={1080}
    fps={30}
    durationInFrames={150}
  />
));
