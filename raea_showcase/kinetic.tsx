import {
  AbsoluteFill,
  Composition,
  Easing,
  Sequence,
  interpolate,
  registerRoot,
  useCurrentFrame,
  useVideoConfig
} from "raea";

const OUT_CUBIC = Easing.out(Easing.cubic);
const IN_OUT = Easing.inOut(Easing.cubic);
const clamp = { extrapolateLeft: "clamp", extrapolateRight: "clamp" } as const;

// Scene 1: Kinetic Brand Title & Reveal
function IntroScene() {
  const f = useCurrentFrame();
  const titleY = interpolate(f, [0, 20], [60, 0], { ...clamp, easing: OUT_CUBIC });
  const titleOpacity = interpolate(f, [0, 15], [0, 1], clamp);
  const badgeScale = interpolate(f, [10, 25], [0.8, 1], { ...clamp, easing: OUT_CUBIC });
  const badgeOpacity = interpolate(f, [10, 22], [0, 1], clamp);

  return (
    <AbsoluteFill style={{
      background: "radial-gradient(circle at 50% 40%, #1e1b4b 0%, #030712 85%)",
      color: "#f8fafc",
      display: "flex",
      flexDirection: "column",
      justifyContent: "center",
      alignItems: "center",
      fontFamily: "system-ui, -apple-system, sans-serif"
    }}>
      {/* Glow Backdrop */}
      <div style={{
        position: "absolute",
        width: 600,
        height: 600,
        borderRadius: "50%",
        background: "radial-gradient(circle, rgba(129, 140, 248, 0.25) 0%, transparent 70%)",
        filter: "blur(60px)",
        pointerEvents: "none"
      }} />

      {/* Pill Badge */}
      <div style={{
        background: "rgba(99, 102, 241, 0.2)",
        border: "1px solid rgba(165, 180, 252, 0.4)",
        borderRadius: 999,
        padding: "10px 24px",
        fontSize: 22,
        fontWeight: 700,
        color: "#c7d2fe",
        letterSpacing: "0.1em",
        textTransform: "uppercase",
        marginBottom: 28,
        transform: `scale(${badgeScale})`,
        opacity: badgeOpacity
      }}>
        GPU Engine for AI Agents
      </div>

      {/* Hero Title */}
      <div style={{
        fontSize: 104,
        fontWeight: 900,
        letterSpacing: "-0.03em",
        transform: `translateY(${titleY}px)`,
        opacity: titleOpacity,
        textAlign: "center",
        lineHeight: 1.1,
        background: "linear-gradient(135deg, #ffffff 40%, #a5b4fc 100%)",
        WebkitBackgroundClip: "text",
        WebkitTextFillColor: "transparent"
      }}>
        RENDER ANYTHING
      </div>

      <div style={{
        fontSize: 32,
        color: "#94a3b8",
        marginTop: 20,
        opacity: interpolate(f, [15, 30], [0, 1], clamp),
        transform: `translateY(${interpolate(f, [15, 30], [20, 0], { ...clamp, easing: OUT_CUBIC })}px)`
      }}>
        React + TypeScript on Bevy GPU
      </div>
    </AbsoluteFill>
  );
}

// Scene 2: High Velocity Feature Cards
function FeaturesScene() {
  const f = useCurrentFrame();

  const cards = [
    { title: "75+ FPS Renders", desc: "Native GPU pipeline via Bevy & OpenH264", color: "#38bdf8", delay: 0 },
    { title: "React & TS Code", desc: "Compositions as frame-pure functions", color: "#818cf8", delay: 8 },
    { title: "Zero Cloud Fees", desc: "100% Local execution on your own hardware", color: "#34d399", delay: 16 }
  ];

  return (
    <AbsoluteFill style={{
      background: "#030712",
      color: "#f8fafc",
      display: "flex",
      flexDirection: "column",
      justifyContent: "center",
      alignItems: "center",
      padding: "0 100px",
      fontFamily: "system-ui, -apple-system, sans-serif"
    }}>
      <div style={{
        fontSize: 38,
        fontWeight: 800,
        color: "#c7d2fe",
        marginBottom: 48,
        letterSpacing: "0.05em",
        textTransform: "uppercase"
      }}>
        Core Capabilities
      </div>

      <div style={{ display: "flex", gap: 32, width: "100%", justifyContent: "center" }}>
        {cards.map((c, i) => {
          const cardF = Math.max(0, f - c.delay);
          const y = interpolate(cardF, [0, 18], [50, 0], { ...clamp, easing: OUT_CUBIC });
          const op = interpolate(cardF, [0, 14], [0, 1], clamp);
          const scale = interpolate(cardF, [0, 18], [0.92, 1], { ...clamp, easing: OUT_CUBIC });

          return (
            <div key={i} style={{
              flex: 1,
              maxWidth: 380,
              background: "rgba(15, 23, 42, 0.8)",
              border: `1px solid rgba(255, 255, 255, 0.1)`,
              borderTop: `3px solid ${c.color}`,
              borderRadius: 20,
              padding: "40px 32px",
              boxShadow: "0 20px 40px rgba(0,0,0,0.6)",
              transform: `translateY(${y}px) scale(${scale})`,
              opacity: op
            }}>
              <div style={{ fontSize: 32, fontWeight: 800, color: c.color, marginBottom: 14 }}>
                {c.title}
              </div>
              <div style={{ fontSize: 20, color: "#94a3b8", lineHeight: 1.5 }}>
                {c.desc}
              </div>
            </div>
          );
        })}
      </div>
    </AbsoluteFill>
  );
}

// Scene 3: Metric Stat & Outro
function OutroScene() {
  const f = useCurrentFrame();
  const progress = interpolate(f, [5, 40], [0, 100], { ...clamp, easing: OUT_CUBIC });
  const count = Math.round(interpolate(f, [5, 40], [0, 60], { ...clamp, easing: OUT_CUBIC }));

  return (
    <AbsoluteFill style={{
      background: "radial-gradient(circle at 50% 60%, #064e3b 0%, #030712 80%)",
      color: "#f8fafc",
      display: "flex",
      flexDirection: "column",
      justifyContent: "center",
      alignItems: "center",
      fontFamily: "system-ui, -apple-system, sans-serif"
    }}>
      <div style={{ fontSize: 28, fontWeight: 700, color: "#6ee7b7", letterSpacing: "0.15em", textTransform: "uppercase", marginBottom: 12 }}>
        Render Speed Benchmark
      </div>

      <div style={{ fontSize: 130, fontWeight: 900, color: "#ffffff", letterSpacing: "-0.04em", lineHeight: 1 }}>
        {count} <span style={{ fontSize: 60, color: "#34d399" }}>FPS</span>
      </div>

      <div style={{ width: 500, height: 16, background: "rgba(255,255,255,0.1)", borderRadius: 999, marginTop: 40, overflow: "hidden", border: "1px solid rgba(255,255,255,0.2)" }}>
        <div style={{ width: `${progress}%`, height: "100%", background: "linear-gradient(90deg, #10b981, #34d399)", borderRadius: 999 }} />
      </div>

      <div style={{ marginTop: 48, fontSize: 24, color: "#94a3b8" }}>
        Engine Ready · Integrated into Antigravity
      </div>
    </AbsoluteFill>
  );
}

function ShowcaseComposition() {
  return (
    <AbsoluteFill style={{ background: "#030712" }}>
      <Sequence from={0} durationInFrames={60}>
        <IntroScene />
      </Sequence>
      <Sequence from={60} durationInFrames={60}>
        <FeaturesScene />
      </Sequence>
      <Sequence from={120} durationInFrames={60}>
        <OutroScene />
      </Sequence>
    </AbsoluteFill>
  );
}

registerRoot(() => (
  <Composition
    id="kinetic-showcase"
    component={ShowcaseComposition}
    width={1920}
    height={1080}
    fps={30}
    durationInFrames={180}
  />
));
