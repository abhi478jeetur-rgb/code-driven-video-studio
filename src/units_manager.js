// =============================================================================
// REGNUM: UNITS & ANIMATION MANAGER
// Dual Support: Living Stylized Colosseum Army & Poly Haven CC0 PBR 3D Models
// =============================================================================

const TILE_PITCH = 2.8;
const BOARD_SURFACE_Y = 0.9;

export function squareToWorld(sq) {
  const c = sq.charCodeAt(0) - 97; // 0 to 7 (a to h)
  const r = parseInt(sq[1], 10) - 1; // 0 to 7 (1 to 8)
  return {
    x: (c - 3.5) * TILE_PITCH,
    y: BOARD_SURFACE_Y,
    z: (r - 3.5) * TILE_PITCH
  };
}

// 4x4 Column-Major Matrix utilities
export function setMatrixTRS(out, px, py, pz, qx, qy, qz, qw, sx, sy, sz) {
  const x2 = qx + qx, y2 = qy + qy, z2 = qz + qz;
  const xx = qx * x2, xy = qx * y2, xz = qx * z2;
  const yy = qy * y2, yz = qy * z2, zz = qz * z2;
  const wx = qw * x2, wy = qw * y2, wz = qw * z2;

  out[0] = (1 - (yy + zz)) * sx;
  out[1] = (xy + wz) * sx;
  out[2] = (xz - wy) * sx;
  out[3] = 0;

  out[4] = (xy - wz) * sy;
  out[5] = (1 - (xx + zz)) * sy;
  out[6] = (yz + wx) * sy;
  out[7] = 0;

  out[8] = (xz + wy) * sz;
  out[9] = (yz - wx) * sz;
  out[10] = (1 - (xx + yy)) * sz;
  out[11] = 0;

  out[12] = px;
  out[13] = py;
  out[14] = pz;
  out[15] = 1;
}

export function quatFromEuler([x = 0, y = 0, z = 0]) {
  const c1 = Math.cos(x / 2), s1 = Math.sin(x / 2);
  const c2 = Math.cos(y / 2), s2 = Math.sin(y / 2);
  const c3 = Math.cos(z / 2), s3 = Math.sin(z / 2);
  return [
    s1 * c2 * c3 + c1 * s2 * s3,
    c1 * s2 * c3 - s1 * c2 * s3,
    c1 * c2 * s3 + s1 * s2 * c3,
    c1 * c2 * c3 - s1 * s2 * s3
  ];
}

export function quatRotateVec3(q, [x, y, z]) {
  const [qx, qy, qz, qw] = q;
  const ix = qw * x + qy * z - qz * y;
  const iy = qw * y + qz * x - qx * z;
  const iz = qw * z + qx * y - qy * x;
  const iw = -qx * x - qy * y - qz * z;
  return [
    ix * qw + iw * -qx + iy * -qz - iz * -qy,
    iy * qw + iw * -qy + iz * -qx - ix * -qz,
    iz * qw + iw * -qz + ix * -qy - iy * -qx
  ];
}

export function quatMultiply([ax, ay, az, aw], [bx, by, bz, bw]) {
  return [
    aw * bx + ax * bw + ay * bz - az * by,
    aw * by - ax * bz + ay * bw + az * bx,
    aw * bz + ax * by - ay * bx + az * bw,
    aw * bw - ax * bx - ay * by - az * bz
  ];
}

export class UnitsManager {
  constructor(sceneParts, polyHavenPartsByName = null) {
    this.partsByName = new Map();
    for (const p of sceneParts) {
      if (p.name) this.partsByName.set(p.name, p);
    }
    this.polyHavenPartsByName = polyHavenPartsByName || new Map();

    this.pieceObjects = new Map(); // id -> piece state
    this.squareToPiece = new Map(); // 'e4' -> piece
    this.capturedPieces = { w: [], b: [] };
    this.activeAnimation = null;
    this.renderStyle = 'army'; // 'army', 'polyhaven', 'hybrid'

    this.initPieces();
  }

  setStyle(style) {
    this.renderStyle = style;
    for (const p of this.pieceObjects.values()) {
      this.updatePieceMeshTRS(p, 0, 0, 1.0);
    }
  }

  initPieces() {
    this.pieceObjects.clear();
    this.squareToPiece.clear();
    this.capturedPieces = { w: [], b: [] };

    const backRank = ['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r'];

    // Blue Kingdom (White in FIDE rules, South side, facing North towards Red Kingdom)
    for (let c = 0; c < 8; c++) {
      const file = String.fromCharCode(97 + c);

      // Pawn
      const pSq = `${file}2`;
      const pId = `unit_w_p_${c}`;
      const pWorld = squareToWorld(pSq);
      const pawnObj = {
        id: pId,
        chessId: `piece_w_p_${c}`,
        type: 'p',
        color: 'w',
        square: pSq,
        x: pWorld.x,
        y: pWorld.y,
        z: pWorld.z,
        yaw: 0,
        alive: true,
        parts: [
          { name: `${pId}_body`, offset: [0, 0, 0], scale: [1.1, 1.1, 1.1] },
          { name: `${pId}_head`, offset: [0, 1.25, 0], scale: [0.38, 0.38, 0.38] },
          { name: `${pId}_shield`, offset: [-0.42, 0.65, 0.15], scale: [0.12, 0.75, 0.48] }
        ],
        polyHavenNames: [`piece_pawn_white_0${c + 1}`]
      };
      this.pieceObjects.set(pId, pawnObj);
      this.squareToPiece.set(pSq, pawnObj);

      // Officer
      const oSq = `${file}1`;
      const oType = backRank[c];
      const oId = `unit_w_${oType}_${c}`;
      const oWorld = squareToWorld(oSq);
      const scaleY = oType === 'r' ? 1.4 : oType === 'n' ? 1.3 : oType === 'b' ? 1.4 : oType === 'q' ? 1.55 : 1.68;
      const officerObj = {
        id: oId,
        chessId: `piece_w_${oType}_${c}`,
        type: oType,
        color: 'w',
        square: oSq,
        x: oWorld.x,
        y: oWorld.y,
        z: oWorld.z,
        yaw: 0,
        alive: true,
        parts: [
          { name: `${oId}_body`, offset: [0, 0, 0], scale: [1.2, scaleY, 1.2] },
          { name: `${oId}_trim`, offset: [0, scaleY * 0.95, 0], scale: [0.45, 0.25, 0.45] }
        ],
        polyHavenNames: this.getPolyHavenOfficerNames('white', oType, c)
      };
      this.pieceObjects.set(oId, officerObj);
      this.squareToPiece.set(oSq, officerObj);
    }

    // Red Kingdom (Black in FIDE rules, North side, facing South towards Blue Kingdom)
    for (let c = 0; c < 8; c++) {
      const file = String.fromCharCode(97 + c);

      // Pawn
      const pSq = `${file}7`;
      const pId = `unit_b_p_${c}`;
      const pWorld = squareToWorld(pSq);
      const pawnObj = {
        id: pId,
        chessId: `piece_b_p_${c}`,
        type: 'p',
        color: 'b',
        square: pSq,
        x: pWorld.x,
        y: pWorld.y,
        z: pWorld.z,
        yaw: Math.PI,
        alive: true,
        parts: [
          { name: `${pId}_body`, offset: [0, 0, 0], scale: [1.1, 1.1, 1.1] },
          { name: `${pId}_head`, offset: [0, 1.25, 0], scale: [0.38, 0.38, 0.38] },
          { name: `${pId}_shield`, offset: [0.42, 0.65, -0.15], scale: [0.12, 0.75, 0.48] }
        ],
        polyHavenNames: [`piece_pawn_black_0${c + 1}`]
      };
      this.pieceObjects.set(pId, pawnObj);
      this.squareToPiece.set(pSq, pawnObj);

      // Officer
      const oSq = `${file}8`;
      const oType = backRank[c];
      const oId = `unit_b_${oType}_${c}`;
      const oWorld = squareToWorld(oSq);
      const scaleY = oType === 'r' ? 1.4 : oType === 'n' ? 1.3 : oType === 'b' ? 1.4 : oType === 'q' ? 1.55 : 1.68;
      const officerObj = {
        id: oId,
        chessId: `piece_b_${oType}_${c}`,
        type: oType,
        color: 'b',
        square: oSq,
        x: oWorld.x,
        y: oWorld.y,
        z: oWorld.z,
        yaw: Math.PI,
        alive: true,
        parts: [
          { name: `${oId}_body`, offset: [0, 0, 0], scale: [1.2, scaleY, 1.2] },
          { name: `${oId}_trim`, offset: [0, scaleY * 0.95, 0], scale: [0.45, 0.25, 0.45] }
        ],
        polyHavenNames: this.getPolyHavenOfficerNames('black', oType, c)
      };
      this.pieceObjects.set(oId, officerObj);
      this.squareToPiece.set(oSq, officerObj);
    }

    // Apply initial transforms
    for (const p of this.pieceObjects.values()) {
      this.updatePieceMeshTRS(p, 0, 0, 1.0);
    }
  }

  getPolyHavenOfficerNames(color, type, c) {
    if (type === 'r') return [c === 0 ? `piece_rook_${color}_01` : `piece_rook_${color}_02`];
    if (type === 'n') return [c === 1 ? `piece_knight_${color}_01` : `piece_knight_${color}_02`];
    if (type === 'b') return color === 'white' ? (c === 2 ? ['Cylinder003', 'Cylinder003_1'] : ['Cylinder001', 'Cylinder001_1']) : (c === 2 ? ['Cylinder022', 'Cylinder022_1'] : ['Cylinder025', 'Cylinder025_1']);
    if (type === 'q') return [`piece_queen_${color}`];
    if (type === 'k') return [`piece_king_${color}`];
    return [];
  }

  updatePieceMeshTRS(p, bobY = 0, strikeRot = 0, scaleMult = 1.0) {
    const showArmy = p.alive && (this.renderStyle === 'army' || this.renderStyle === 'hybrid');
    const showPolyHaven = p.alive && (this.renderStyle === 'polyhaven' || this.renderStyle === 'hybrid');

    // 1. Procedural Armored Army Parts
    for (const sub of p.parts) {
      const part = this.partsByName.get(sub.name);
      if (!part) continue;

      if (!showArmy) {
        setMatrixTRS(part.matrix, 0, -100, 0, 0, 0, 0, 1, 0.001, 0.001, 0.001);
      } else {
        const qYaw = quatFromEuler([0, p.yaw, 0]);
        const qStrike = quatFromEuler([strikeRot, 0, 0]);
        const qTotal = quatMultiply(qYaw, qStrike);
        const rotOff = quatRotateVec3(qYaw, sub.offset);

        const px = p.x + rotOff[0];
        const py = p.y + rotOff[1] + bobY;
        const pz = p.z + rotOff[2];

        const sx = sub.scale[0] * scaleMult;
        const sy = sub.scale[1] * scaleMult;
        const sz = sub.scale[2] * scaleMult;

        setMatrixTRS(part.matrix, px, py, pz, qTotal[0], qTotal[1], qTotal[2], qTotal[3], sx, sy, sz);
      }
    }

    // 2. Poly Haven PBR 3D Models
    for (const phName of p.polyHavenNames) {
      const part = this.polyHavenPartsByName.get(phName);
      if (!part) continue;

      if (!showPolyHaven) {
        setMatrixTRS(part.matrix, 0, -100, 0, 0, 0, 0, 1, 0.0001, 0.0001, 0.0001);
      } else {
        const qYaw = quatFromEuler([0, p.yaw, 0]);
        const qStrike = quatFromEuler([strikeRot, 0, 0]);
        const qTotal = quatMultiply(qYaw, qStrike);

        const py = p.y + bobY;
        const s = 28.0 * scaleMult;

        setMatrixTRS(part.matrix, p.x, py, p.z, qTotal[0], qTotal[1], qTotal[2], qTotal[3], s, s, s);
      }
    }
  }

  // Animation Update Tick (called every RAF)
  update(deltaMs) {
    if (!this.activeAnimation) return;

    const anim = this.activeAnimation;
    anim.elapsed += deltaMs;
    const t = Math.min(1.0, anim.elapsed / anim.duration);

    if (anim.type === 'move') {
      // Smooth march tween
      const p = anim.piece;
      const ease = t < 0.5 ? 2 * t * t : -1 + (4 - 2 * t) * t;
      p.x = anim.startX + (anim.endX - anim.startX) * ease;
      p.z = anim.startZ + (anim.endZ - anim.startZ) * ease;

      // Realistic marching step-bob (bouncing footstep)
      const marchBob = Math.sin(t * Math.PI) * 0.45 + Math.abs(Math.sin(t * Math.PI * 4)) * 0.2;
      this.updatePieceMeshTRS(p, marchBob, 0, 1.0);

      if (t >= 1.0) {
        p.x = anim.endX;
        p.z = anim.endZ;
        this.updatePieceMeshTRS(p, 0, 0, 1.0);
        this.activeAnimation = null;
        if (anim.onComplete) anim.onComplete();
      }
    } else if (anim.type === 'combat') {
      // Epic combat clash: Attacker lunges forward, Defender recoils & collapses
      const { attacker, defender } = anim;

      if (t < 0.35) {
        // Phase 1: Attacker lunges forward with weapon swing
        const subT = t / 0.35;
        const lungeProg = Math.sin(subT * Math.PI);
        const strikeRot = (attacker.color === 'w' ? -1 : 1) * 0.55 * lungeProg;
        this.updatePieceMeshTRS(attacker, 0.3 * lungeProg, strikeRot, 1.0);
        this.updatePieceMeshTRS(defender, 0, 0, 1.0);
      } else if (t < 0.70) {
        // Phase 2: Weapon impact & defender recoil
        const subT = (t - 0.35) / 0.35;
        if (!anim.impactPlayed) {
          anim.impactPlayed = true;
          if (anim.onImpact) anim.onImpact();
        }
        const recoilProg = Math.sin(subT * Math.PI);
        const recoilRot = (defender.color === 'w' ? 1 : -1) * 0.65 * recoilProg;
        const recoilBob = recoilProg * 0.25;

        this.updatePieceMeshTRS(attacker, 0.1, 0, 1.0);
        this.updatePieceMeshTRS(defender, recoilBob, recoilRot, 1.0);
      } else {
        // Phase 3: Defender defeat & dissolution, attacker steps onto target square
        const subT = (t - 0.70) / 0.30;
        const scaleMult = Math.max(0.001, 1.0 - subT);
        const sinkY = -subT * 1.5;

        // Attacker settles onto final square
        attacker.x = anim.endX;
        attacker.z = anim.endZ;
        this.updatePieceMeshTRS(attacker, 0, 0, 1.0);
        this.updatePieceMeshTRS(defender, sinkY, 0.8 * subT, scaleMult);
      }

      if (t >= 1.0) {
        defender.alive = false;
        this.updatePieceMeshTRS(defender, -100, 0, 0.001);
        this.activeAnimation = null;
        if (anim.onComplete) anim.onComplete();
      }
    }
  }

  // Start Move Animation
  startMove(fromSq, toSq, isCapture, onImpact, onComplete) {
    const piece = this.squareToPiece.get(fromSq);
    if (!piece) {
      if (onComplete) onComplete();
      return;
    }

    const targetPiece = this.squareToPiece.get(toSq);
    const targetWorld = squareToWorld(toSq);

    this.squareToPiece.delete(fromSq);
    this.squareToPiece.set(toSq, piece);
    piece.square = toSq;

    if (isCapture && targetPiece && targetPiece.alive) {
      this.capturedPieces[targetPiece.color].push(targetPiece.type);

      this.activeAnimation = {
        type: 'combat',
        attacker: piece,
        defender: targetPiece,
        startX: piece.x,
        startZ: piece.z,
        endX: targetWorld.x,
        endZ: targetWorld.z,
        elapsed: 0,
        duration: 950, // 950ms cinematic combat sequence
        impactPlayed: false,
        onImpact,
        onComplete
      };
    } else {
      this.activeAnimation = {
        type: 'move',
        piece,
        startX: piece.x,
        startZ: piece.z,
        endX: targetWorld.x,
        endZ: targetWorld.z,
        elapsed: 0,
        duration: 520, // 520ms smooth marching tween
        onComplete
      };
    }
  }
}
