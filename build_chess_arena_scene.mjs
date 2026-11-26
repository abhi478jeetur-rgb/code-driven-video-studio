import { createAgentScene, loadAllAgentSceneModules } from '67js/addons/agent-scene';
import { writeFile } from 'node:fs/promises';

console.log('--- Generating 3D Living Battle Chess Arena Scene ---');
await loadAllAgentSceneModules();

function quatFromEuler([x = 0, y = 0, z = 0]) {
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

// -----------------------------------------------------------------------------
// 1. Geometries
// -----------------------------------------------------------------------------
const geometries = [
  // Board & Arena Environment
  { id: 'geo_tile_box', type: 'box', bevel: 0.04 },
  { id: 'geo_board_border', type: 'box', bevel: 0.08 },
  { id: 'geo_colosseum_floor', type: 'cylinder', segments: 64, bevel: 0.1 },
  { id: 'geo_colosseum_wall', type: 'cylinder', segments: 48, bevel: 0.1 },
  { id: 'geo_pillar_col', type: 'cylinder', segments: 24, bevel: 0.06 },
  { id: 'geo_pillar_cap', type: 'box', bevel: 0.05 },
  { id: 'geo_torch_bowl', type: 'cylinder', segments: 16, bevel: 0.05 },
  { id: 'geo_torch_flame', type: 'sphere', segments: 16, rings: 12 },
  { id: 'geo_banner_cloth', type: 'box', bevel: 0.02 },
  { id: 'geo_grandstand_tier', type: 'box', bevel: 0.06 },

  // Royal Balcony & Thrones
  { id: 'geo_balcony_dais', type: 'box', bevel: 0.1 },
  { id: 'geo_balcony_pillar', type: 'cylinder', segments: 24, bevel: 0.05 },
  { id: 'geo_balcony_canopy', type: 'box', bevel: 0.08 },
  { id: 'geo_throne_seat', type: 'box', bevel: 0.08 },
  { id: 'geo_throne_back', type: 'box', bevel: 0.06 },
  { id: 'geo_table_pedestal', type: 'cylinder', segments: 24, bevel: 0.04 },
  { id: 'geo_table_top', type: 'cylinder', segments: 32, bevel: 0.03 },
  { id: 'geo_mini_board', type: 'box', bevel: 0.02 },

  // Sitting Kings Anatomy
  { id: 'geo_king_torso_sit', type: 'box', bevel: 0.12, subdivisions: 4 },
  { id: 'geo_king_head', type: 'box', bevel: 0.12, subdivisions: 4 },
  { id: 'geo_king_crown', type: 'cylinder', segments: 16, bevel: 0.04 },
  { id: 'geo_king_cape_sit', type: 'box', bevel: 0.04 },

  // Piece Anatomy: Pawn (Soldier)
  { id: 'geo_pawn_body', type: 'box', bevel: 0.1, subdivisions: 4 },
  { id: 'geo_pawn_head', type: 'sphere', segments: 24, rings: 16 },
  { id: 'geo_pawn_shield', type: 'box', bevel: 0.06 },
  { id: 'geo_pawn_spear', type: 'cylinder', segments: 12, bevel: 0.01 },
  { id: 'geo_pawn_spear_tip', type: 'cylinder', segments: 8, bevel: 0.02 },

  // Piece Anatomy: Knight (War Cavalry)
  { id: 'geo_horse_body', type: 'box', bevel: 0.12, subdivisions: 4 },
  { id: 'geo_horse_neck', type: 'box', bevel: 0.08 },
  { id: 'geo_horse_head', type: 'box', bevel: 0.08 },
  { id: 'geo_horse_leg', type: 'cylinder', segments: 12, bevel: 0.02 },
  { id: 'geo_rider_torso', type: 'box', bevel: 0.08 },
  { id: 'geo_rider_lance', type: 'cylinder', segments: 12, bevel: 0.01 },

  // Piece Anatomy: Bishop (Arch-Mage)
  { id: 'geo_mage_robe', type: 'cylinder', segments: 24, bevel: 0.08 },
  { id: 'geo_mage_head', type: 'sphere', segments: 24, rings: 16 },
  { id: 'geo_mage_hood', type: 'box', bevel: 0.08 },
  { id: 'geo_mage_staff', type: 'cylinder', segments: 16, bevel: 0.02 },
  { id: 'geo_mage_orb', type: 'sphere', segments: 24, rings: 16 },

  // Piece Anatomy: Rook (Siege Golem)
  { id: 'geo_golem_torso', type: 'box', bevel: 0.16, subdivisions: 4 },
  { id: 'geo_golem_head', type: 'box', bevel: 0.08 },
  { id: 'geo_golem_shoulder', type: 'box', bevel: 0.1 },
  { id: 'geo_golem_arm', type: 'box', bevel: 0.08 },
  { id: 'geo_golem_hammer_fist', type: 'box', bevel: 0.06 },

  // Piece Anatomy: Queen (Valkyrie General)
  { id: 'geo_queen_torso', type: 'box', bevel: 0.1, subdivisions: 4 },
  { id: 'geo_queen_head', type: 'sphere', segments: 24, rings: 16 },
  { id: 'geo_queen_tiara', type: 'cylinder', segments: 16, bevel: 0.03 },
  { id: 'geo_queen_cape', type: 'box', bevel: 0.02 },
  { id: 'geo_queen_blade', type: 'box', bevel: 0.02 },

  // Piece Anatomy: King Avatar (Field Champion)
  { id: 'geo_king_champ_torso', type: 'box', bevel: 0.14, subdivisions: 4 },
  { id: 'geo_king_champ_sword', type: 'box', bevel: 0.02 },
  { id: 'geo_unit_shadow', type: 'cylinder', segments: 24 }
];

// -----------------------------------------------------------------------------
// 2. Materials
// -----------------------------------------------------------------------------
const materials = [
  // Board & Colosseum Materials
  { id: 'mat_tile_white', color: [0.92, 0.9, 0.86], metallic: 0.08, roughness: 0.28 },
  { id: 'mat_tile_black', color: [0.12, 0.13, 0.15], metallic: 0.25, roughness: 0.32 },
  { id: 'mat_board_frame', color: [0.25, 0.16, 0.1], metallic: 0.45, roughness: 0.5 },
  { id: 'mat_board_gold_trim', color: [1.0, 0.8, 0.2], metallic: 0.95, roughness: 0.18, emission: 0.4 },
  { id: 'mat_arena_sand', color: [0.22, 0.2, 0.18], metallic: 0.05, roughness: 0.9 },
  { id: 'mat_colosseum_stone', color: [0.42, 0.4, 0.38], metallic: 0.1, roughness: 0.75 },
  { id: 'mat_torch_iron', color: [0.15, 0.16, 0.18], metallic: 0.9, roughness: 0.3 },
  { id: 'mat_fire_flame', color: [1.0, 0.45, 0.05], emission: 12.0, roughness: 0.0 },
  { id: 'mat_banner_red', color: [0.75, 0.08, 0.12], metallic: 0.05, roughness: 0.7 },
  { id: 'mat_banner_gold', color: [0.95, 0.75, 0.15], metallic: 0.1, roughness: 0.6 },

  // Balcony & Throne Materials
  { id: 'mat_balcony_marble', color: [0.75, 0.74, 0.72], metallic: 0.15, roughness: 0.45 },
  { id: 'mat_throne_gold', color: [1.0, 0.82, 0.18], metallic: 0.96, roughness: 0.15 },
  { id: 'mat_throne_obsidian', color: [0.08, 0.09, 0.11], metallic: 0.8, roughness: 0.25 },
  { id: 'mat_throne_cushion_red', color: [0.65, 0.05, 0.08], metallic: 0.05, roughness: 0.8 },
  { id: 'mat_throne_cushion_blue', color: [0.08, 0.25, 0.55], metallic: 0.05, roughness: 0.8 },

  // White Army Materials (Solaris: Gleaming Silver Armor, Radiant Gold, Glowing Cyan)
  { id: 'mat_white_steel', color: [0.88, 0.9, 0.94], metallic: 0.9, roughness: 0.18 },
  { id: 'mat_white_gold', color: [1.0, 0.82, 0.15], metallic: 0.95, roughness: 0.15 },
  { id: 'mat_white_cloth', color: [0.95, 0.95, 0.98], metallic: 0.05, roughness: 0.5 },
  { id: 'mat_white_glow', color: [0.1, 0.95, 1.0], emission: 9.0, roughness: 0.05 },

  // Black Army Materials (Umbra: Obsidian Steel, Bronze Trim, Glowing Crimson)
  { id: 'mat_black_steel', color: [0.12, 0.13, 0.16], metallic: 0.85, roughness: 0.22 },
  { id: 'mat_black_bronze', color: [0.82, 0.52, 0.22], metallic: 0.92, roughness: 0.25 },
  { id: 'mat_black_cloth', color: [0.45, 0.04, 0.08], metallic: 0.05, roughness: 0.6 },
  { id: 'mat_black_glow', color: [1.0, 0.08, 0.12], emission: 9.5, roughness: 0.05 },

  // Shared Unit Materials
  { id: 'mat_unit_shadow', color: [0.03, 0.04, 0.06], metallic: 0.0, roughness: 1.0 },
  { id: 'mat_leather_brown', color: [0.32, 0.2, 0.14], metallic: 0.05, roughness: 0.65 },
  { id: 'mat_flesh_face', color: [0.85, 0.68, 0.55], metallic: 0.02, roughness: 0.5 }
];

// -----------------------------------------------------------------------------
// 3. Nodes Assembly
// -----------------------------------------------------------------------------
const nodes = [];
let nodeId = 0;
function addNode(n) {
  n.id = n.id || `node_${nodeId++}`;
  nodes.push(n);
  return n;
}

// 1. Colosseum Sand Arena Ground
addNode({
  id: 'colosseum_ground',
  geometry: 'geo_colosseum_floor',
  material: 'mat_arena_sand',
  translation: [0, -0.2, 0],
  scale: [38, 0.4, 38]
});

// Colosseum Perimeter Wall
addNode({
  id: 'colosseum_outer_wall',
  geometry: 'geo_colosseum_wall',
  material: 'mat_colosseum_stone',
  translation: [0, 4.0, 0],
  scale: [36, 8.0, 36]
});

// 2. The 8x8 Chessboard Tiles & Golden Border
const TILE_SIZE = 2.8;
const BOARD_RADIUS = 3.5 * TILE_SIZE; // 9.8m

// Outer Board Wooden/Stone Frame
addNode({
  id: 'chess_board_frame',
  geometry: 'geo_board_border',
  material: 'mat_board_frame',
  translation: [0, 0.06, 0],
  scale: [24.0, 0.25, 24.0]
});
// Gold inner border inlay
addNode({
  id: 'chess_board_gold_inlay',
  geometry: 'geo_board_border',
  material: 'mat_board_gold_trim',
  translation: [0, 0.18, 0],
  scale: [22.8, 0.06, 22.8]
});

// 64 Tiles Generation
for (let row = 0; row < 8; row++) {
  for (let col = 0; col < 8; col++) {
    const isWhite = (row + col) % 2 === 1;
    const tx = (col - 3.5) * TILE_SIZE;
    const tz = (row - 3.5) * TILE_SIZE;
    const tileName = `${String.fromCharCode(97 + col)}${row + 1}`; // e.g. "e4"

    addNode({
      id: `tile_${tileName}`,
      geometry: 'geo_tile_box',
      material: isWhite ? 'mat_tile_white' : 'mat_tile_black',
      translation: [tx, 0.14, tz],
      scale: [TILE_SIZE * 0.98, 0.18, TILE_SIZE * 0.98]
    });
  }
}

// 3. Colosseum Pillars with Burning Torches (8 pillars)
const NUM_PILLARS = 8;
const PILLAR_R = 19.5;
for (let i = 0; i < NUM_PILLARS; i++) {
  const theta = (i / NUM_PILLARS) * Math.PI * 2;
  const px = Math.sin(theta) * PILLAR_R;
  const pz = Math.cos(theta) * PILLAR_R;
  const pillH = 10.0;

  addNode({
    id: `pillar_${i}`,
    geometry: 'geo_pillar_col',
    material: 'mat_colosseum_stone',
    translation: [px, pillH / 2, pz],
    scale: [1.2, pillH, 1.2]
  });

  addNode({
    id: `pillar_cap_${i}`,
    geometry: 'geo_pillar_cap',
    material: 'mat_colosseum_stone',
    translation: [px, pillH + 0.35, pz],
    scale: [1.8, 0.7, 1.8]
  });

  // Torch Bowl & Flame
  addNode({
    id: `torch_bowl_${i}`,
    geometry: 'geo_torch_bowl',
    material: 'mat_torch_iron',
    translation: [px, pillH + 0.85, pz],
    scale: [0.9, 0.5, 0.9]
  });
  addNode({
    id: `torch_flame_${i}`,
    geometry: 'geo_torch_flame',
    material: 'mat_fire_flame',
    translation: [px, pillH + 1.25, pz],
    scale: [0.45, 0.65, 0.45]
  });
}

// 4. The Royal Balcony (High Tier - Above South Rank 1, z = -17.5m, y = 7.5m)
const BALCONY_Z = -17.5;
const BALCONY_Y = 7.5;

// Raised Stone Dais
addNode({
  id: 'balcony_dais',
  geometry: 'geo_balcony_dais',
  material: 'mat_balcony_marble',
  translation: [0, BALCONY_Y - 0.4, BALCONY_Z],
  scale: [14.0, 0.8, 8.0]
});

// Balcony Support Columns
addNode({
  id: 'balcony_col_l',
  geometry: 'geo_balcony_pillar',
  material: 'mat_colosseum_stone',
  translation: [-5.8, BALCONY_Y / 2, BALCONY_Z + 3.2],
  scale: [1.2, BALCONY_Y, 1.2]
});
addNode({
  id: 'balcony_col_r',
  geometry: 'geo_balcony_pillar',
  material: 'mat_colosseum_stone',
  translation: [5.8, BALCONY_Y / 2, BALCONY_Z + 3.2],
  scale: [1.2, BALCONY_Y, 1.2]
});

// Overhead Royal Canopy Arch
addNode({
  id: 'balcony_canopy',
  geometry: 'geo_balcony_canopy',
  material: 'mat_throne_gold',
  translation: [0, BALCONY_Y + 5.5, BALCONY_Z],
  scale: [14.5, 0.6, 8.5]
});

// White Throne (West side of table)
addNode({
  id: 'throne_white_seat',
  geometry: 'geo_throne_seat',
  material: 'mat_throne_gold',
  translation: [-2.8, BALCONY_Y + 0.6, BALCONY_Z],
  scale: [1.6, 1.0, 1.5]
});
addNode({
  id: 'throne_white_back',
  geometry: 'geo_throne_back',
  material: 'mat_throne_cushion_blue',
  translation: [-2.8, BALCONY_Y + 1.9, BALCONY_Z - 0.65],
  scale: [1.5, 2.4, 0.3]
});

// Black Throne (East side of table)
addNode({
  id: 'throne_black_seat',
  geometry: 'geo_throne_seat',
  material: 'mat_throne_obsidian',
  translation: [2.8, BALCONY_Y + 0.6, BALCONY_Z],
  scale: [1.6, 1.0, 1.5]
});
addNode({
  id: 'throne_black_back',
  geometry: 'geo_throne_back',
  material: 'mat_throne_cushion_red',
  translation: [2.8, BALCONY_Y + 1.9, BALCONY_Z - 0.65],
  scale: [1.5, 2.4, 0.3]
});

// Royal Marble Strategy Table between Thrones
addNode({
  id: 'royal_table_pedestal',
  geometry: 'geo_table_pedestal',
  material: 'mat_balcony_marble',
  translation: [0, BALCONY_Y + 0.5, BALCONY_Z + 0.8],
  scale: [0.8, 1.0, 0.8]
});
addNode({
  id: 'royal_table_top',
  geometry: 'geo_table_top',
  material: 'mat_balcony_marble',
  translation: [0, BALCONY_Y + 1.05, BALCONY_Z + 0.8],
  scale: [2.8, 0.15, 2.8]
});
// Miniature 3D Chessboard on the table
addNode({
  id: 'mini_table_board',
  geometry: 'geo_mini_board',
  material: 'mat_board_gold_trim',
  translation: [0, BALCONY_Y + 1.15, BALCONY_Z + 0.8],
  scale: [1.8, 0.05, 1.8]
});

// 5. Sitting Kings (Emperor Solaris & Warlord Umbra)
// White King Solaris (Sitting on Left Throne)
addNode({
  id: 'king_solaris_torso',
  geometry: 'geo_king_torso_sit',
  material: 'mat_white_steel',
  translation: [-2.8, BALCONY_Y + 1.3, BALCONY_Z],
  scale: [0.95, 0.95, 0.75]
});
addNode({
  id: 'king_solaris_head',
  geometry: 'geo_king_head',
  material: 'mat_white_steel',
  translation: [-2.8, BALCONY_Y + 2.05, BALCONY_Z + 0.05],
  scale: [0.5, 0.5, 0.5]
});
addNode({
  id: 'king_solaris_crown',
  geometry: 'geo_king_crown',
  material: 'mat_white_gold',
  translation: [-2.8, BALCONY_Y + 2.45, BALCONY_Z + 0.05],
  scale: [0.55, 0.3, 0.55]
});

// Black King Umbra (Sitting on Right Throne)
addNode({
  id: 'king_umbra_torso',
  geometry: 'geo_king_torso_sit',
  material: 'mat_black_steel',
  translation: [2.8, BALCONY_Y + 1.3, BALCONY_Z],
  scale: [0.95, 0.95, 0.75]
});
addNode({
  id: 'king_umbra_head',
  geometry: 'geo_king_head',
  material: 'mat_black_steel',
  translation: [2.8, BALCONY_Y + 2.05, BALCONY_Z + 0.05],
  scale: [0.5, 0.5, 0.5]
});
addNode({
  id: 'king_umbra_crown',
  geometry: 'geo_king_crown',
  material: 'mat_black_bronze',
  translation: [2.8, BALCONY_Y + 2.45, BALCONY_Z + 0.05],
  scale: [0.55, 0.3, 0.55]
});

// -----------------------------------------------------------------------------
// 6. The 32 Living Chess Piece Rigs
// -----------------------------------------------------------------------------
function buildLivingPiece(id, type, color, square) {
  const isWhite = color === 'w';
  const matArmor = isWhite ? 'mat_white_steel' : 'mat_black_steel';
  const matAccent = isWhite ? 'mat_white_gold' : 'mat_black_bronze';
  const matGlow = isWhite ? 'mat_white_glow' : 'mat_black_glow';
  const matCloth = isWhite ? 'mat_white_cloth' : 'mat_black_cloth';

  const col = square.charCodeAt(0) - 97; // 0..7
  const row = parseInt(square[1]) - 1;   // 0..7
  const px = (col - 3.5) * TILE_SIZE;
  const pz = (row - 3.5) * TILE_SIZE;
  const py = 0.25;
  const rotY = isWhite ? 0 : Math.PI; // Face opponent
  const qUnit = quatFromEuler([0, rotY, 0]);

  // Shadow disc for every unit
  addNode({
    id: `${id}_shadow`,
    geometry: 'geo_unit_shadow',
    material: 'mat_unit_shadow',
    translation: [px, 0.24, pz],
    scale: [1.1, 0.02, 1.1]
  });

  if (type === 'p') {
    // PAWN: Legionnaire Soldier (Torso, Helmet, Shield, Spear)
    addNode({
      id: `${id}_body`,
      geometry: 'geo_pawn_body',
      material: matArmor,
      translation: [px, py + 0.75, pz],
      rotation: qUnit,
      scale: [0.55, 0.7, 0.4]
    });
    addNode({
      id: `${id}_head`,
      geometry: 'geo_pawn_head',
      material: matArmor,
      translation: [px, py + 1.25, pz],
      rotation: qUnit,
      scale: [0.38, 0.42, 0.38]
    });
    // Glowing visor
    addNode({
      id: `${id}_visor`,
      geometry: 'geo_pawn_body',
      material: matGlow,
      translation: [px, py + 1.25, pz + (isWhite ? 0.2 : -0.2)],
      rotation: qUnit,
      scale: [0.28, 0.1, 0.06]
    });
    // Tower Shield (held in left hand)
    const sx = px + (isWhite ? -0.42 : 0.42);
    addNode({
      id: `${id}_shield`,
      geometry: 'geo_pawn_shield',
      material: matAccent,
      translation: [sx, py + 0.75, pz + (isWhite ? 0.22 : -0.22)],
      rotation: qUnit,
      scale: [0.15, 0.85, 0.55]
    });
    // Spear (held in right hand)
    const wx = px + (isWhite ? 0.42 : -0.42);
    addNode({
      id: `${id}_spear`,
      geometry: 'geo_pawn_spear',
      material: 'mat_torch_iron',
      translation: [wx, py + 1.05, pz],
      rotation: quatFromEuler([0.15 * (isWhite ? 1 : -1), rotY, 0]),
      scale: [0.06, 1.7, 0.06]
    });
    addNode({
      id: `${id}_spear_tip`,
      geometry: 'geo_pawn_spear_tip',
      material: matGlow,
      translation: [wx, py + 1.95, pz + (isWhite ? 0.12 : -0.12)],
      rotation: qUnit,
      scale: [0.12, 0.35, 0.12]
    });
  } else if (type === 'n') {
    // KNIGHT: Armored War Cavalry (Horse Body, Neck, Head + Mounted Lance)
    addNode({
      id: `${id}_horse_body`,
      geometry: 'geo_horse_body',
      material: matArmor,
      translation: [px, py + 0.85, pz],
      rotation: qUnit,
      scale: [0.75, 0.65, 1.4]
    });
    addNode({
      id: `${id}_horse_neck`,
      geometry: 'geo_horse_neck',
      material: matArmor,
      translation: [px, py + 1.35, pz + (isWhite ? 0.55 : -0.55)],
      rotation: quatFromEuler([0.45 * (isWhite ? 1 : -1), rotY, 0]),
      scale: [0.45, 0.75, 0.55]
    });
    addNode({
      id: `${id}_horse_head`,
      geometry: 'geo_horse_head',
      material: matAccent,
      translation: [px, py + 1.75, pz + (isWhite ? 0.8 : -0.8)],
      rotation: qUnit,
      scale: [0.42, 0.48, 0.7]
    });
    // Glowing Horse Eyes
    addNode({
      id: `${id}_horse_eye`,
      geometry: 'geo_pawn_head',
      material: matGlow,
      translation: [px, py + 1.82, pz + (isWhite ? 0.95 : -0.95)],
      rotation: qUnit,
      scale: [0.15, 0.15, 0.15]
    });
    // Heavy War Lance
    addNode({
      id: `${id}_lance`,
      geometry: 'geo_rider_lance',
      material: matAccent,
      translation: [px + (isWhite ? 0.45 : -0.45), py + 1.45, pz + (isWhite ? 0.5 : -0.5)],
      rotation: quatFromEuler([0.2 * (isWhite ? 1 : -1), rotY, 0]),
      scale: [0.08, 2.3, 0.08]
    });
  } else if (type === 'b') {
    // BISHOP: Arch-Mage / War Priest (Robe, Hood, Runed Staff, Floating Glowing Orb)
    addNode({
      id: `${id}_robe`,
      geometry: 'geo_mage_robe',
      material: matCloth,
      translation: [px, py + 0.75, pz],
      rotation: qUnit,
      scale: [0.65, 1.3, 0.65]
    });
    addNode({
      id: `${id}_hood`,
      geometry: 'geo_mage_hood',
      material: matArmor,
      translation: [px, py + 1.55, pz],
      rotation: qUnit,
      scale: [0.45, 0.55, 0.45]
    });
    // Arcane Staff
    addNode({
      id: `${id}_staff`,
      geometry: 'geo_mage_staff',
      material: matAccent,
      translation: [px + 0.45, py + 1.15, pz + (isWhite ? 0.2 : -0.2)],
      rotation: qUnit,
      scale: [0.07, 2.1, 0.07]
    });
    // Floating Glowing Orb on staff tip
    addNode({
      id: `${id}_orb`,
      geometry: 'geo_mage_orb',
      material: matGlow,
      translation: [px + 0.45, py + 2.25, pz + (isWhite ? 0.2 : -0.2)],
      scale: [0.3, 0.3, 0.3]
    });
  } else if (type === 'r') {
    // ROOK: Colossal Siege Golem (Granite Fortress Body, Hammer Fists, Glowing Core)
    addNode({
      id: `${id}_golem_body`,
      geometry: 'geo_golem_torso',
      material: matArmor,
      translation: [px, py + 1.1, pz],
      rotation: qUnit,
      scale: [1.2, 1.25, 0.95]
    });
    addNode({
      id: `${id}_golem_head`,
      geometry: 'geo_golem_head',
      material: matAccent,
      translation: [px, py + 1.85, pz],
      rotation: qUnit,
      scale: [0.65, 0.55, 0.6]
    });
    // Glowing Core in Golem Chest
    addNode({
      id: `${id}_golem_core`,
      geometry: 'geo_mage_orb',
      material: matGlow,
      translation: [px, py + 1.15, pz + (isWhite ? 0.48 : -0.48)],
      scale: [0.35, 0.35, 0.2]
    });
    // Hammer Fists
    addNode({
      id: `${id}_fist_l`,
      geometry: 'geo_golem_hammer_fist',
      material: matAccent,
      translation: [px - 0.85, py + 0.85, pz],
      rotation: qUnit,
      scale: [0.45, 0.65, 0.55]
    });
    addNode({
      id: `${id}_fist_r`,
      geometry: 'geo_golem_hammer_fist',
      material: matAccent,
      translation: [px + 0.85, py + 0.85, pz],
      rotation: qUnit,
      scale: [0.45, 0.65, 0.55]
    });
  } else if (type === 'q') {
    // QUEEN: Valkyrie General / Shadow Empress (Winged Tiara, Cloak, Dual Plasma Blades)
    addNode({
      id: `${id}_queen_torso`,
      geometry: 'geo_queen_torso',
      material: matArmor,
      translation: [px, py + 1.05, pz],
      rotation: qUnit,
      scale: [0.65, 0.95, 0.48]
    });
    addNode({
      id: `${id}_queen_head`,
      geometry: 'geo_queen_head',
      material: matArmor,
      translation: [px, py + 1.7, pz],
      rotation: qUnit,
      scale: [0.42, 0.45, 0.42]
    });
    addNode({
      id: `${id}_queen_tiara`,
      geometry: 'geo_queen_tiara',
      material: matAccent,
      translation: [px, py + 1.95, pz],
      rotation: qUnit,
      scale: [0.48, 0.18, 0.48]
    });
    addNode({
      id: `${id}_queen_cape`,
      geometry: 'geo_queen_cape',
      material: matCloth,
      translation: [px, py + 0.95, pz + (isWhite ? -0.28 : 0.28)],
      rotation: quatFromEuler([0.15 * (isWhite ? 1 : -1), rotY, 0]),
      scale: [0.75, 1.35, 0.05]
    });
    // Dual Glowing Blades
    addNode({
      id: `${id}_blade_l`,
      geometry: 'geo_queen_blade',
      material: matGlow,
      translation: [px - 0.55, py + 0.95, pz + (isWhite ? 0.35 : -0.35)],
      rotation: quatFromEuler([0.35 * (isWhite ? 1 : -1), rotY, 0]),
      scale: [0.06, 1.4, 0.15]
    });
    addNode({
      id: `${id}_blade_r`,
      geometry: 'geo_queen_blade',
      material: matGlow,
      translation: [px + 0.55, py + 0.95, pz + (isWhite ? 0.35 : -0.35)],
      rotation: quatFromEuler([0.35 * (isWhite ? 1 : -1), rotY, 0]),
      scale: [0.06, 1.4, 0.15]
    });
  } else if (type === 'k') {
    // KING: Sovereign Battle Champion (Royal Crown, Lion-Embossed Plate, Greatsword)
    addNode({
      id: `${id}_king_torso`,
      geometry: 'geo_king_champ_torso',
      material: matArmor,
      translation: [px, py + 1.15, pz],
      rotation: qUnit,
      scale: [0.85, 1.1, 0.6]
    });
    addNode({
      id: `${id}_king_head`,
      geometry: 'geo_pawn_head',
      material: matArmor,
      translation: [px, py + 1.85, pz],
      rotation: qUnit,
      scale: [0.48, 0.5, 0.48]
    });
    addNode({
      id: `${id}_king_crown`,
      geometry: 'geo_king_crown',
      material: matAccent,
      translation: [px, py + 2.2, pz],
      rotation: qUnit,
      scale: [0.55, 0.32, 0.55]
    });
    // Massive Royal Greatsword planted in front
    addNode({
      id: `${id}_greatsword`,
      geometry: 'geo_king_champ_sword',
      material: matAccent,
      translation: [px + 0.35, py + 1.05, pz + (isWhite ? 0.45 : -0.45)],
      rotation: quatFromEuler([-0.1 * (isWhite ? 1 : -1), rotY, 0]),
      scale: [0.12, 1.9, 0.22]
    });
  }
}

// Instantiate White Army (Rank 1 & 2)
const backRankPieces = ['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r'];
for (let c = 0; c < 8; c++) {
  const file = String.fromCharCode(97 + c);
  // Pawns (Rank 2)
  buildLivingPiece(`piece_w_p_${c}`, 'p', 'w', `${file}2`);
  // Officers (Rank 1)
  buildLivingPiece(`piece_w_${backRankPieces[c]}_${c}`, backRankPieces[c], 'w', `${file}1`);
}

// Instantiate Black Army (Rank 7 & 8)
for (let c = 0; c < 8; c++) {
  const file = String.fromCharCode(97 + c);
  // Pawns (Rank 7)
  buildLivingPiece(`piece_b_p_${c}`, 'p', 'b', `${file}7`);
  // Officers (Rank 8)
  buildLivingPiece(`piece_b_${backRankPieces[c]}_${c}`, backRankPieces[c], 'b', `${file}8`);
}

// -----------------------------------------------------------------------------
// 7. Environment & Lighting Configuration
// -----------------------------------------------------------------------------
const sceneRecipe = {
  format: '67js.scene',
  schemaVersion: 1,
  camera: {
    // Default Tactical Overview Looking across the arena towards the Royal Balcony
    eye: [0, 18.0, 18.5],
    target: [0, 1.2, -1.0],
    fov: 48,
    near: 0.2,
    far: 450
  },
  environment: {
    setup: 'daylight',
    lightDirection: [0.35, 0.85, 0.4],
    keyColor: [1.8, 1.5, 1.2],
    keyIntensity: 2.1,
    ambientIntensity: 0.45,
    volumeFog: {
      density: 0.003,
      color: [0.08, 0.09, 0.16],
      minimum: [-100, -5, -100],
      maximum: [100, 50, 100]
    }
  },
  effects: {
    exposure: 1.15,
    bloom: {
      strength: 0.45,
      threshold: 0.85,
      radius: 1
    },
    ambientOcclusion: 0.48
  },
  geometries,
  materials,
  nodes
};

console.log(`Compiling 3D Chess Arena Scene (${nodes.length} nodes, ${geometries.length} geometries, ${materials.length} materials)...`);
const scene = createAgentScene(sceneRecipe);
console.log(`Scene compiled successfully! Total parts created: ${scene.parts.length}`);

await writeFile('d:/Desktop/2D illustration maker/chess_arena_scene.json', JSON.stringify(sceneRecipe, null, 2));
console.log('Saved d:/Desktop/2D illustration maker/chess_arena_scene.json');
