// =============================================================================
// REGNUM: 3D DIORAMA SCENE BUILDER (Matching D:\Downloads\Nov 09 - 09_36 Concept Art)
// =============================================================================

export function buildChessArenaRecipe() {
  const geometries = [
    // Basic Shapes
    { id: 'g-box', type: 'box', bevel: 0 },
    { id: 'g-box-bev', type: 'box', bevel: 0.04 },
    { id: 'g-cyl', type: 'cylinder', segments: 24, bevel: 0 },
    { id: 'g-cyl-bev', type: 'cylinder', segments: 24, bevel: 0.03 },
    { id: 'g-cyl-smooth', type: 'cylinder', segments: 32, bevel: 0.02 },
    { id: 'g-sphere', type: 'sphere', segments: 24, rings: 16 },
    { id: 'g-torus', type: 'torus', segments: 24, sides: 16, tubeRadius: 0.12 },
    { id: 'g-grid', type: 'grid', segments: 24 },

    // Roof & Pavilion Geometries (Lathe Profiles)
    {
      id: 'g-conical-roof',
      type: 'lathe',
      segments: 24,
      profile: [
        [0, 3.2],
        [0.08, 3.1],
        [0.2, 2.8],
        [0.5, 2.3],
        [0.9, 1.6],
        [1.4, 0.8],
        [1.9, 0.1],
        [2.0, 0.0],
        [1.85, -0.15],
        [0, -0.15]
      ]
    },
    {
      id: 'g-roof-finial',
      type: 'lathe',
      segments: 16,
      profile: [
        [0, 0.8],
        [0.04, 0.7],
        [0.12, 0.5],
        [0.05, 0.35],
        [0.15, 0.2],
        [0.08, 0.05],
        [0, 0]
      ]
    },
    {
      id: 'g-tree-crown',
      type: 'sphere',
      segments: 16,
      rings: 12
    },
    {
      id: 'g-tree-trunk',
      type: 'cylinder',
      segments: 12,
      bevel: 0.02
    },

    // Stylized Chess Units (Lathe Profiles matching Concept Art)
    {
      id: 'g-pawn-body',
      type: 'lathe',
      segments: 20,
      profile: [
        [0, 0], [0.38, 0], [0.4, 0.08], [0.34, 0.15], [0.28, 0.45],
        [0.24, 0.75], [0.28, 0.85], [0.22, 0.95], [0.12, 1.0], [0, 1.0]
      ]
    },
    {
      id: 'g-knight-body',
      type: 'lathe',
      segments: 20,
      profile: [
        [0, 0], [0.42, 0], [0.44, 0.08], [0.38, 0.2], [0.32, 0.55],
        [0.26, 0.85], [0.34, 1.0], [0.3, 1.15], [0.15, 1.25], [0, 1.25]
      ]
    },
    {
      id: 'g-bishop-body',
      type: 'lathe',
      segments: 20,
      profile: [
        [0, 0], [0.4, 0], [0.42, 0.08], [0.35, 0.2], [0.28, 0.6],
        [0.24, 0.9], [0.28, 1.05], [0.2, 1.2], [0.08, 1.35], [0, 1.4]
      ]
    },
    {
      id: 'g-rook-body',
      type: 'cylinder',
      segments: 24,
      bevel: 0.03
    },
    {
      id: 'g-queen-body',
      type: 'lathe',
      segments: 24,
      profile: [
        [0, 0], [0.44, 0], [0.46, 0.08], [0.38, 0.25], [0.3, 0.7],
        [0.26, 1.0], [0.32, 1.2], [0.28, 1.35], [0.22, 1.5], [0, 1.55]
      ]
    },
    {
      id: 'g-king-body',
      type: 'lathe',
      segments: 24,
      profile: [
        [0, 0], [0.46, 0], [0.48, 0.08], [0.4, 0.25], [0.32, 0.75],
        [0.28, 1.1], [0.35, 1.3], [0.3, 1.45], [0.24, 1.6], [0, 1.68]
      ]
    }
  ];

  const materials = [
    // World & Architecture Materials
    {
      id: 'm-grass',
      color: [0.46, 0.70, 0.24],
      metallic: 0,
      roughness: 0.88,
      pattern: { type: 'noise', size: 1.5, colors: [[0.40, 0.64, 0.20], [0.52, 0.75, 0.28]], bump: 0.15 }
    },
    {
      id: 'm-dirt-path',
      color: [0.76, 0.66, 0.46],
      metallic: 0,
      roughness: 0.82,
      pattern: { type: 'stone', size: 0.8, colors: [[0.68, 0.58, 0.40], [0.82, 0.72, 0.52]], bump: 0.25 }
    },
    {
      id: 'm-castle-stone',
      color: [0.68, 0.66, 0.63],
      metallic: 0,
      roughness: 0.75,
      pattern: { type: 'bricks', size: 0.6, count: 6, colors: [[0.58, 0.56, 0.53], [0.74, 0.72, 0.69], [0.48, 0.46, 0.43]], bump: 0.35 }
    },
    {
      id: 'm-stone-trim',
      color: [0.55, 0.53, 0.50],
      metallic: 0,
      roughness: 0.7
    },
    {
      id: 'm-gold-trim',
      color: [0.96, 0.76, 0.18],
      metallic: 0.85,
      roughness: 0.26,
      specular: 1.4,
      specularColor: [1.0, 0.9, 0.6]
    },
    {
      id: 'm-silver-trim',
      color: [0.82, 0.85, 0.90],
      metallic: 0.9,
      roughness: 0.25
    },

    // Red Kingdom Materials
    {
      id: 'm-red-roof',
      color: [0.82, 0.22, 0.16],
      metallic: 0.05,
      roughness: 0.6,
      pattern: { type: 'tiles', size: 0.4, count: 8, colors: [[0.72, 0.18, 0.12], [0.88, 0.26, 0.20]], bump: 0.3 }
    },
    {
      id: 'm-red-fabric',
      color: [0.80, 0.14, 0.12],
      metallic: 0,
      roughness: 0.85,
      doubleSided: true,
      sheenColor: [0.95, 0.35, 0.25],
      sheenRoughness: 0.5
    },
    {
      id: 'm-red-armor',
      color: [0.76, 0.14, 0.12],
      metallic: 0.55,
      roughness: 0.28,
      clearcoat: 0.5,
      clearcoatRoughness: 0.2
    },

    // Blue Kingdom Materials
    {
      id: 'm-blue-roof',
      color: [0.18, 0.38, 0.80],
      metallic: 0.05,
      roughness: 0.6,
      pattern: { type: 'tiles', size: 0.4, count: 8, colors: [[0.12, 0.28, 0.70], [0.24, 0.46, 0.88]], bump: 0.3 }
    },
    {
      id: 'm-blue-fabric',
      color: [0.12, 0.28, 0.74],
      metallic: 0,
      roughness: 0.85,
      doubleSided: true,
      sheenColor: [0.25, 0.45, 0.95],
      sheenRoughness: 0.5
    },
    {
      id: 'm-blue-armor',
      color: [0.15, 0.32, 0.72],
      metallic: 0.55,
      roughness: 0.28,
      clearcoat: 0.5,
      clearcoatRoughness: 0.2
    },

    // Chessboard Tile Materials
    {
      id: 'm-board-light',
      color: [0.93, 0.89, 0.82],
      metallic: 0.02,
      roughness: 0.22,
      clearcoat: 0.45,
      clearcoatRoughness: 0.15,
      pattern: { type: 'marble', size: 0.5, colors: [[0.88, 0.84, 0.77], [0.98, 0.95, 0.89]], bump: 0.08 }
    },
    {
      id: 'm-board-dark',
      color: [0.32, 0.29, 0.28],
      metallic: 0.05,
      roughness: 0.32,
      clearcoat: 0.3,
      clearcoatRoughness: 0.2,
      pattern: { type: 'marble', size: 0.5, colors: [[0.24, 0.21, 0.20], [0.38, 0.35, 0.34]], bump: 0.1 }
    },

    // Props & Foliage Materials
    {
      id: 'm-wood-oak',
      color: [0.52, 0.35, 0.20],
      metallic: 0,
      roughness: 0.72,
      pattern: { type: 'wood', size: 0.3, colors: [[0.42, 0.28, 0.15], [0.60, 0.42, 0.25]], bump: 0.25 }
    },
    {
      id: 'm-tree-leaf',
      color: [0.35, 0.62, 0.20],
      metallic: 0,
      roughness: 0.82,
      pattern: { type: 'noise', size: 0.6, colors: [[0.28, 0.54, 0.16], [0.42, 0.70, 0.24]], bump: 0.2 }
    },
    {
      id: 'm-tent-canvas',
      color: [0.92, 0.88, 0.78],
      metallic: 0,
      roughness: 0.88,
      doubleSided: true
    },
    {
      id: 'm-steel-weapon',
      color: [0.85, 0.88, 0.92],
      metallic: 0.95,
      roughness: 0.22,
      specular: 1.5
    }
  ];

  const nodes = [
    { id: 'world-root', translation: [0, 0, 0] },

    // 1. Lush Green Ground Landscape
    {
      id: 'landscape-ground',
      parent: 'world-root',
      geometry: 'g-grid',
      material: 'm-grass',
      scale: [90, 1, 90],
      translation: [0, -0.05, 0]
    },

    // Dirt Paths Outside Gates
    {
      id: 'path-south',
      parent: 'world-root',
      geometry: 'g-box',
      material: 'm-dirt-path',
      scale: [5, 0.04, 18],
      translation: [0, -0.02, 28]
    },
    {
      id: 'path-north',
      parent: 'world-root',
      geometry: 'g-box',
      material: 'm-dirt-path',
      scale: [5, 0.04, 18],
      translation: [0, -0.02, -28]
    },

    // 2. Central Chessboard Dais Platform
    { id: 'board-group', parent: 'world-root', translation: [0, 0, 0] },
    // Outer stone plinth
    {
      id: 'board-plinth',
      parent: 'board-group',
      geometry: 'g-box-bev',
      material: 'm-castle-stone',
      scale: [25.8, 0.7, 25.8],
      translation: [0, 0.35, 0]
    },
    // Upper gold trim frame
    {
      id: 'board-gold-frame',
      parent: 'board-group',
      geometry: 'g-box',
      material: 'm-gold-trim',
      scale: [23.4, 0.12, 23.4],
      translation: [0, 0.76, 0]
    },
    // Corner Gold Bracket Accents (4 corners)
    { id: 'board-corner-ne', parent: 'board-group', geometry: 'g-box-bev', material: 'm-gold-trim', scale: [1.8, 0.82, 1.8], translation: [12.0, 0.41, -12.0] },
    { id: 'board-corner-nw', parent: 'board-group', geometry: 'g-box-bev', material: 'm-gold-trim', scale: [1.8, 0.82, 1.8], translation: [-12.0, 0.41, -12.0] },
    { id: 'board-corner-se', parent: 'board-group', geometry: 'g-box-bev', material: 'm-gold-trim', scale: [1.8, 0.82, 1.8], translation: [12.0, 0.41, 12.0] },
    { id: 'board-corner-sw', parent: 'board-group', geometry: 'g-box-bev', material: 'm-gold-trim', scale: [1.8, 0.82, 1.8], translation: [-12.0, 0.41, 12.0] }
  ];

  // 64 Chessboard Squares (Alternating Light & Dark Marble Tiles)
  const TILE_PITCH = 2.8;
  for (let r = 0; r < 8; r++) {
    for (let c = 0; c < 8; c++) {
      const isLight = (r + c) % 2 === 1;
      const file = String.fromCharCode(97 + c);
      const rank = r + 1;
      const sqId = `tile-${file}${rank}`;
      const px = (c - 3.5) * TILE_PITCH;
      const pz = (r - 3.5) * TILE_PITCH;

      nodes.push({
        id: sqId,
        parent: 'board-group',
        geometry: 'g-box-bev',
        material: isLight ? 'm-board-light' : 'm-board-dark',
        scale: [TILE_PITCH * 0.97, 0.14, TILE_PITCH * 0.97],
        translation: [px, 0.82, pz]
      });
    }
  }

  // 3. Castle Fortress Walls Enclosing the Arena
  nodes.push({ id: 'fortress-group', parent: 'world-root', translation: [0, 0, 0] });

  // North & South Wall Segments (East and West sides of the central pavilions)
  // North Wall West Segment
  nodes.push(
    { id: 'wall-nw-body', parent: 'fortress-group', geometry: 'g-box-bev', material: 'm-castle-stone', scale: [12, 3.8, 2.2], translation: [-11.5, 1.9, -19] },
    { id: 'wall-nw-walk', parent: 'fortress-group', geometry: 'g-box', material: 'm-stone-trim', scale: [12.4, 0.25, 2.5], translation: [-11.5, 3.9, -19] }
  );
  // North Wall East Segment
  nodes.push(
    { id: 'wall-ne-body', parent: 'fortress-group', geometry: 'g-box-bev', material: 'm-castle-stone', scale: [12, 3.8, 2.2], translation: [11.5, 1.9, -19] },
    { id: 'wall-ne-walk', parent: 'fortress-group', geometry: 'g-box', material: 'm-stone-trim', scale: [12.4, 0.25, 2.5], translation: [11.5, 3.9, -19] }
  );

  // South Wall West Segment
  nodes.push(
    { id: 'wall-sw-body', parent: 'fortress-group', geometry: 'g-box-bev', material: 'm-castle-stone', scale: [12, 3.8, 2.2], translation: [-11.5, 1.9, 19] },
    { id: 'wall-sw-walk', parent: 'fortress-group', geometry: 'g-box', material: 'm-stone-trim', scale: [12.4, 0.25, 2.5], translation: [-11.5, 3.9, 19] }
  );
  // South Wall East Segment
  nodes.push(
    { id: 'wall-se-body', parent: 'fortress-group', geometry: 'g-box-bev', material: 'm-castle-stone', scale: [12, 3.8, 2.2], translation: [11.5, 1.9, 19] },
    { id: 'wall-se-walk', parent: 'fortress-group', geometry: 'g-box', material: 'm-stone-trim', scale: [12.4, 0.25, 2.5], translation: [11.5, 3.9, 19] }
  );

  // East & West Curtain Walls (Left & Right Flanks)
  nodes.push(
    { id: 'wall-west-body', parent: 'fortress-group', geometry: 'g-box-bev', material: 'm-castle-stone', scale: [2.2, 3.8, 32], translation: [-19, 1.9, 0] },
    { id: 'wall-west-walk', parent: 'fortress-group', geometry: 'g-box', material: 'm-stone-trim', scale: [2.5, 0.25, 32.4], translation: [-19, 3.9, 0] },
    { id: 'wall-east-body', parent: 'fortress-group', geometry: 'g-box-bev', material: 'm-castle-stone', scale: [2.2, 3.8, 32], translation: [19, 1.9, 0] },
    { id: 'wall-east-walk', parent: 'fortress-group', geometry: 'g-box', material: 'm-stone-trim', scale: [2.5, 0.25, 32.4], translation: [19, 3.9, 0] }
  );

  // Crenellations along West Wall
  for (let z = -14; z <= 14; z += 3.5) {
    nodes.push({
      id: `crenel-w-${z}`,
      parent: 'fortress-group',
      geometry: 'g-box-bev',
      material: 'm-castle-stone',
      scale: [0.45, 0.85, 1.8],
      translation: [-17.9, 4.4, z]
    });
  }
  // Crenellations along East Wall
  for (let z = -14; z <= 14; z += 3.5) {
    nodes.push({
      id: `crenel-e-${z}`,
      parent: 'fortress-group',
      geometry: 'g-box-bev',
      material: 'm-castle-stone',
      scale: [0.45, 0.85, 1.8],
      translation: [17.9, 4.4, z]
    });
  }

  // 4. Four Round Corner Watchtowers (2 Red Towers North, 2 Blue Towers South)
  function createTower(id, x, z, isRed) {
    const roofMat = isRed ? 'm-red-roof' : 'm-blue-roof';
    const flagMat = isRed ? 'm-red-fabric' : 'm-blue-fabric';

    return [
      // Tower Group
      { id: `${id}-group`, parent: 'fortress-group', translation: [x, 0, z] },
      // Base plinth ring
      { id: `${id}-base`, parent: `${id}-group`, geometry: 'g-cyl-bev', material: 'm-stone-trim', scale: [3.4, 0.8, 3.4], translation: [0, 0.4, 0] },
      // Main stone shaft
      { id: `${id}-shaft`, parent: `${id}-group`, geometry: 'g-cyl', material: 'm-castle-stone', scale: [2.8, 7.5, 2.8], translation: [0, 4.15, 0] },
      // Corbelled gallery ring
      { id: `${id}-corbel`, parent: `${id}-group`, geometry: 'g-cyl-bev', material: 'm-stone-trim', scale: [3.6, 0.8, 3.6], translation: [0, 8.0, 0] },
      // Gallery parapet / battlements
      { id: `${id}-parapet`, parent: `${id}-group`, geometry: 'g-cyl', material: 'm-castle-stone', scale: [3.5, 1.2, 3.5], translation: [0, 8.8, 0] },
      // Conical Roof
      { id: `${id}-roof`, parent: `${id}-group`, geometry: 'g-conical-roof', material: roofMat, scale: [1.85, 1.6, 1.85], translation: [0, 9.4, 0] },
      // Gold Finial
      { id: `${id}-finial`, parent: `${id}-group`, geometry: 'g-roof-finial', material: 'm-gold-trim', scale: [0.8, 1.0, 0.8], translation: [0, 14.2, 0] },
      // Pennant Flag
      { id: `${id}-flag`, parent: `${id}-group`, geometry: 'g-box', material: flagMat, scale: [0.04, 0.85, 1.8], translation: [0, 14.8, 0.9] }
    ];
  }

  // Red Towers (North-West & North-East)
  nodes.push(...createTower('tower-nw', -19, -19, true));
  nodes.push(...createTower('tower-ne', 19, -19, true));
  // Blue Towers (South-West & South-East)
  nodes.push(...createTower('tower-sw', -19, 19, false));
  nodes.push(...createTower('tower-se', 19, 19, false));

  // 5. RED KINGDOM ROYAL PAVILION / BALCONY (North Center)
  nodes.push(
    { id: 'red-pavilion-group', parent: 'fortress-group', translation: [0, 0, -19] },
    // Foundation stone terrace
    { id: 'red-terrace-base', parent: 'red-pavilion-group', geometry: 'g-box-bev', material: 'm-castle-stone', scale: [11.5, 4.2, 5.5], translation: [0, 2.1, 0] },
    // Balcony floor slab
    { id: 'red-balcony-floor', parent: 'red-pavilion-group', geometry: 'g-box-bev', material: 'm-stone-trim', scale: [12.0, 0.4, 5.8], translation: [0, 4.3, 0] },
    // Royal red carpet runner
    { id: 'red-carpet', parent: 'red-pavilion-group', geometry: 'g-box', material: 'm-red-fabric', scale: [3.8, 0.08, 5.2], translation: [0, 4.52, 0] },
    // Front Gold Balustrade
    { id: 'red-rail-front', parent: 'red-pavilion-group', geometry: 'g-box', material: 'm-gold-trim', scale: [11.6, 0.85, 0.25], translation: [0, 4.95, 2.7] },
    // Left & Right Balustrade
    { id: 'red-rail-left', parent: 'red-pavilion-group', geometry: 'g-box', material: 'm-gold-trim', scale: [0.25, 0.85, 5.4], translation: [-5.8, 4.95, 0] },
    { id: 'red-rail-right', parent: 'red-pavilion-group', geometry: 'g-box', material: 'm-gold-trim', scale: [0.25, 0.85, 5.4], translation: [5.8, 4.95, 0] },

    // Four Golden Canopy Columns
    { id: 'red-col-fl', parent: 'red-pavilion-group', geometry: 'g-cyl-bev', material: 'm-gold-trim', scale: [0.35, 4.2, 0.35], translation: [-2.2, 6.4, 1.8] },
    { id: 'red-col-fr', parent: 'red-pavilion-group', geometry: 'g-cyl-bev', material: 'm-gold-trim', scale: [0.35, 4.2, 0.35], translation: [2.2, 6.4, 1.8] },
    { id: 'red-col-bl', parent: 'red-pavilion-group', geometry: 'g-cyl-bev', material: 'm-gold-trim', scale: [0.35, 4.2, 0.35], translation: [-2.2, 6.4, -1.8] },
    { id: 'red-col-br', parent: 'red-pavilion-group', geometry: 'g-cyl-bev', material: 'm-gold-trim', scale: [0.35, 4.2, 0.35], translation: [2.2, 6.4, -1.8] },

    // Royal Pagoda Canopy Roof (Red)
    { id: 'red-canopy-box', parent: 'red-pavilion-group', geometry: 'g-box-bev', material: 'm-red-roof', scale: [5.4, 0.8, 4.6], translation: [0, 8.8, 0] },
    { id: 'red-canopy-top', parent: 'red-pavilion-group', geometry: 'g-conical-roof', material: 'm-red-roof', scale: [2.4, 1.8, 2.0], translation: [0, 9.2, 0] },
    { id: 'red-canopy-finial', parent: 'red-pavilion-group', geometry: 'g-roof-finial', material: 'm-gold-trim', scale: [0.7, 1.2, 0.7], translation: [0, 14.5, 0] },

    // Drapes / Curtains (Red velvet with gold sheen)
    { id: 'red-curtain-l', parent: 'red-pavilion-group', geometry: 'g-box', material: 'm-red-fabric', scale: [0.35, 3.6, 1.8], translation: [-2.1, 6.5, 0.4] },
    { id: 'red-curtain-r', parent: 'red-pavilion-group', geometry: 'g-box', material: 'm-red-fabric', scale: [0.35, 3.6, 1.8], translation: [2.1, 6.5, 0.4] },
    { id: 'red-valance', parent: 'red-pavilion-group', geometry: 'g-box', material: 'm-gold-trim', scale: [4.8, 0.4, 4.0], translation: [0, 8.4, 0] },

    // Grand Red Throne
    { id: 'red-throne-base', parent: 'red-pavilion-group', geometry: 'g-box-bev', material: 'm-gold-trim', scale: [1.6, 0.5, 1.4], translation: [0, 4.8, -0.6] },
    { id: 'red-throne-cushion', parent: 'red-pavilion-group', geometry: 'g-box-bev', material: 'm-red-fabric', scale: [1.4, 0.4, 1.2], translation: [0, 5.15, -0.6] },
    { id: 'red-throne-back', parent: 'red-pavilion-group', geometry: 'g-box-bev', material: 'm-gold-trim', scale: [1.6, 2.2, 0.3], translation: [0, 6.2, -1.2] },
    { id: 'red-throne-crest', parent: 'red-pavilion-group', geometry: 'g-sphere', material: 'm-gold-trim', scale: [0.4, 0.5, 0.4], translation: [0, 7.4, -1.2] },

    // Red King Figure on Balcony (Emperor Solaris)
    { id: 'red-king-solaris', parent: 'red-pavilion-group', geometry: 'g-king-body', material: 'm-red-armor', scale: [1.3, 1.4, 1.3], translation: [0, 5.3, -0.5] },
    { id: 'red-king-crown', parent: 'red-pavilion-group', geometry: 'g-torus', material: 'm-gold-trim', scale: [0.45, 0.3, 0.45], translation: [0, 7.6, -0.5] },

    // Flanking Royal Banners
    { id: 'red-banner-l', parent: 'red-pavilion-group', geometry: 'g-box', material: 'm-red-fabric', scale: [0.05, 3.2, 1.4], translation: [-4.2, 6.0, 1.5] },
    { id: 'red-banner-r', parent: 'red-pavilion-group', geometry: 'g-box', material: 'm-red-fabric', scale: [0.05, 3.2, 1.4], translation: [4.2, 6.0, 1.5] }
  );

  // 6. BLUE KINGDOM ROYAL PAVILION / BALCONY (South Center)
  nodes.push(
    { id: 'blue-pavilion-group', parent: 'fortress-group', translation: [0, 0, 19] },
    // Foundation stone terrace over castle gate
    { id: 'blue-terrace-base', parent: 'blue-pavilion-group', geometry: 'g-box-bev', material: 'm-castle-stone', scale: [11.5, 4.2, 5.5], translation: [0, 2.1, 0] },
    // Castle Archway Entrance Passage
    { id: 'blue-gate-arch', parent: 'blue-pavilion-group', geometry: 'g-box', material: 'm-stone-trim', scale: [3.8, 3.2, 5.8], translation: [0, 1.6, 0] },
    { id: 'blue-gate-portcullis', parent: 'blue-pavilion-group', geometry: 'g-box', material: 'm-steel-weapon', scale: [3.4, 2.8, 0.15], translation: [0, 1.8, 2.6] },

    // Balcony floor slab
    { id: 'blue-balcony-floor', parent: 'blue-pavilion-group', geometry: 'g-box-bev', material: 'm-stone-trim', scale: [12.0, 0.4, 5.8], translation: [0, 4.3, 0] },
    // Royal blue carpet runner
    { id: 'blue-carpet', parent: 'blue-pavilion-group', geometry: 'g-box', material: 'm-blue-fabric', scale: [3.8, 0.08, 5.2], translation: [0, 4.52, 0] },
    // Front Gold Balustrade
    { id: 'blue-rail-front', parent: 'blue-pavilion-group', geometry: 'g-box', material: 'm-gold-trim', scale: [11.6, 0.85, 0.25], translation: [0, 4.95, -2.7] },
    // Left & Right Balustrade
    { id: 'blue-rail-left', parent: 'blue-pavilion-group', geometry: 'g-box', material: 'm-gold-trim', scale: [0.25, 0.85, 5.4], translation: [-5.8, 4.95, 0] },
    { id: 'blue-rail-right', parent: 'blue-pavilion-group', geometry: 'g-box', material: 'm-gold-trim', scale: [0.25, 0.85, 5.4], translation: [5.8, 4.95, 0] },

    // Four Golden Canopy Columns
    { id: 'blue-col-fl', parent: 'blue-pavilion-group', geometry: 'g-cyl-bev', material: 'm-gold-trim', scale: [0.35, 4.2, 0.35], translation: [-2.2, 6.4, -1.8] },
    { id: 'blue-col-fr', parent: 'blue-pavilion-group', geometry: 'g-cyl-bev', material: 'm-gold-trim', scale: [0.35, 4.2, 0.35], translation: [2.2, 6.4, -1.8] },
    { id: 'blue-col-bl', parent: 'blue-pavilion-group', geometry: 'g-cyl-bev', material: 'm-gold-trim', scale: [0.35, 4.2, 0.35], translation: [-2.2, 6.4, 1.8] },
    { id: 'blue-col-br', parent: 'blue-pavilion-group', geometry: 'g-cyl-bev', material: 'm-gold-trim', scale: [0.35, 4.2, 0.35], translation: [2.2, 6.4, 1.8] },

    // Royal Blue Pagoda Canopy Roof
    { id: 'blue-canopy-box', parent: 'blue-pavilion-group', geometry: 'g-box-bev', material: 'm-blue-roof', scale: [5.4, 0.8, 4.6], translation: [0, 8.8, 0] },
    { id: 'blue-canopy-top', parent: 'blue-pavilion-group', geometry: 'g-conical-roof', material: 'm-blue-roof', scale: [2.4, 1.8, 2.0], translation: [0, 9.2, 0] },
    { id: 'blue-canopy-finial', parent: 'blue-pavilion-group', geometry: 'g-roof-finial', material: 'm-gold-trim', scale: [0.7, 1.2, 0.7], translation: [0, 14.5, 0] },

    // Drapes / Curtains (Blue velvet with silver sheen)
    { id: 'blue-curtain-l', parent: 'blue-pavilion-group', geometry: 'g-box', material: 'm-blue-fabric', scale: [0.35, 3.6, 1.8], translation: [-2.1, 6.5, -0.4] },
    { id: 'blue-curtain-r', parent: 'blue-pavilion-group', geometry: 'g-box', material: 'm-blue-fabric', scale: [0.35, 3.6, 1.8], translation: [2.1, 6.5, -0.4] },
    { id: 'blue-valance', parent: 'blue-pavilion-group', geometry: 'g-box', material: 'm-gold-trim', scale: [4.8, 0.4, 4.0], translation: [0, 8.4, 0] },

    // Grand Blue Throne
    { id: 'blue-throne-base', parent: 'blue-pavilion-group', geometry: 'g-box-bev', material: 'm-gold-trim', scale: [1.6, 0.5, 1.4], translation: [0, 4.8, 0.6] },
    { id: 'blue-throne-cushion', parent: 'blue-pavilion-group', geometry: 'g-box-bev', material: 'm-blue-fabric', scale: [1.4, 0.4, 1.2], translation: [0, 5.15, 0.6] },
    { id: 'blue-throne-back', parent: 'blue-pavilion-group', geometry: 'g-box-bev', material: 'm-gold-trim', scale: [1.6, 2.2, 0.3], translation: [0, 6.2, 1.2] },
    { id: 'blue-throne-crest', parent: 'blue-pavilion-group', geometry: 'g-sphere', material: 'm-gold-trim', scale: [0.4, 0.5, 0.4], translation: [0, 7.4, 1.2] },

    // Blue King Figure on Balcony (Warlord Umbra)
    { id: 'blue-king-umbra', parent: 'blue-pavilion-group', geometry: 'g-king-body', material: 'm-blue-armor', scale: [1.3, 1.4, 1.3], translation: [0, 5.3, 0.5] },
    { id: 'blue-king-crown', parent: 'blue-pavilion-group', geometry: 'g-torus', material: 'm-gold-trim', scale: [0.45, 0.3, 0.45], translation: [0, 7.6, 0.5] },

    // Flanking Royal Banners
    { id: 'blue-banner-l', parent: 'blue-pavilion-group', geometry: 'g-box', material: 'm-blue-fabric', scale: [0.05, 3.2, 1.4], translation: [-4.2, 6.0, -1.5] },
    { id: 'blue-banner-r', parent: 'blue-pavilion-group', geometry: 'g-box', material: 'm-blue-fabric', scale: [0.05, 3.2, 1.4], translation: [4.2, 6.0, -1.5] }
  );

  // 7. Stylized Trees, Camp Tents & Courtyard Props (from Reference Art)
  const trees = [
    [-24, -24], [-27, -16], [-28, 0], [-27, 16], [-24, 24],
    [24, -24], [27, -16], [28, 0], [27, 16], [24, 24],
    [-10, 26], [10, 26], [-10, -26], [10, -26]
  ];
  trees.forEach(([tx, tz], i) => {
    nodes.push(
      { id: `tree-trunk-${i}`, parent: 'world-root', geometry: 'g-tree-trunk', material: 'm-wood-oak', scale: [0.6, 2.5, 0.6], translation: [tx, 1.25, tz] },
      { id: `tree-crown-${i}`, parent: 'world-root', geometry: 'g-tree-crown', material: 'm-tree-leaf', scale: [2.2, 2.6, 2.2], translation: [tx, 3.2, tz] }
    );
  });

  // Camp Tents (2 Red behind north towers, 2 Blue behind south towers)
  nodes.push(
    { id: 'tent-red-1', parent: 'world-root', geometry: 'g-conical-roof', material: 'm-tent-canvas', scale: [1.8, 1.8, 1.8], translation: [-14, 0.9, -22] },
    { id: 'tent-red-2', parent: 'world-root', geometry: 'g-conical-roof', material: 'm-tent-canvas', scale: [1.8, 1.8, 1.8], translation: [14, 0.9, -22] },
    { id: 'tent-blue-1', parent: 'world-root', geometry: 'g-conical-roof', material: 'm-tent-canvas', scale: [1.8, 1.8, 1.8], translation: [-14, 0.9, 22] },
    { id: 'tent-blue-2', parent: 'world-root', geometry: 'g-conical-roof', material: 'm-tent-canvas', scale: [1.8, 1.8, 1.8], translation: [14, 0.9, 22] }
  );

  // Wooden Courtyard Benches
  const benches = [
    [-15, 0.35, -12], [15, 0.35, -12],
    [-15, 0.35, 12], [15, 0.35, 12],
    [-12, 0.35, -16], [12, 0.35, -16]
  ];
  benches.forEach(([bx, by, bz], i) => {
    nodes.push({
      id: `bench-${i}`,
      parent: 'world-root',
      geometry: 'g-box',
      material: 'm-wood-oak',
      scale: [2.4, 0.45, 0.8],
      translation: [bx, by, bz]
    });
  });

  // 8. 32 Living Army Battle Units on the Chessboard
  // Hierarchy: piece_w_* (Blue Kingdom) and piece_b_* (Red Kingdom)
  const backRankTypes = ['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r'];

  // Blue Army (White pieces in FIDE rules, South side)
  for (let c = 0; c < 8; c++) {
    const file = String.fromCharCode(97 + c);
    const px = (c - 3.5) * TILE_PITCH;

    // Pawn
    const pz2 = (1 - 3.5) * TILE_PITCH;
    nodes.push(
      { id: `unit_w_p_${c}_root`, parent: 'board-group', translation: [px, 0.9, pz2] },
      { id: `unit_w_p_${c}_body`, parent: `unit_w_p_${c}_root`, geometry: 'g-pawn-body', material: 'm-blue-armor', scale: [1.1, 1.1, 1.1], translation: [0, 0, 0] },
      { id: `unit_w_p_${c}_head`, parent: `unit_w_p_${c}_root`, geometry: 'g-sphere', material: 'm-silver-trim', scale: [0.38, 0.38, 0.38], translation: [0, 1.25, 0] },
      { id: `unit_w_p_${c}_shield`, parent: `unit_w_p_${c}_root`, geometry: 'g-box-bev', material: 'm-blue-roof', scale: [0.12, 0.75, 0.48], translation: [-0.42, 0.65, 0.15] }
    );

    // Officers
    const oType = backRankTypes[c];
    const pz1 = (0 - 3.5) * TILE_PITCH;
    const geomId = `g-${oType === 'r' ? 'rook' : oType === 'n' ? 'knight' : oType === 'b' ? 'bishop' : oType === 'q' ? 'queen' : 'king'}-body`;
    const scaleY = oType === 'r' ? 1.4 : oType === 'n' ? 1.3 : oType === 'b' ? 1.4 : oType === 'q' ? 1.55 : 1.68;

    nodes.push(
      { id: `unit_w_${oType}_${c}_root`, parent: 'board-group', translation: [px, 0.9, pz1] },
      { id: `unit_w_${oType}_${c}_body`, parent: `unit_w_${oType}_${c}_root`, geometry: geomId, material: 'm-blue-armor', scale: [1.2, scaleY, 1.2], translation: [0, 0, 0] },
      { id: `unit_w_${oType}_${c}_trim`, parent: `unit_w_${oType}_${c}_root`, geometry: 'g-torus', material: 'm-gold-trim', scale: [0.45, 0.25, 0.45], translation: [0, scaleY * 0.95, 0] }
    );
  }

  // Red Army (Black pieces in FIDE rules, North side)
  for (let c = 0; c < 8; c++) {
    const file = String.fromCharCode(97 + c);
    const px = (c - 3.5) * TILE_PITCH;

    // Pawn
    const pz7 = (6 - 3.5) * TILE_PITCH;
    nodes.push(
      { id: `unit_b_p_${c}_root`, parent: 'board-group', translation: [px, 0.9, pz7] },
      { id: `unit_b_p_${c}_body`, parent: `unit_b_p_${c}_root`, geometry: 'g-pawn-body', material: 'm-red-armor', scale: [1.1, 1.1, 1.1], translation: [0, 0, 0] },
      { id: `unit_b_p_${c}_head`, parent: `unit_b_p_${c}_root`, geometry: 'g-sphere', material: 'm-gold-trim', scale: [0.38, 0.38, 0.38], translation: [0, 1.25, 0] },
      { id: `unit_b_p_${c}_shield`, parent: `unit_b_p_${c}_root`, geometry: 'g-box-bev', material: 'm-red-roof', scale: [0.12, 0.75, 0.48], translation: [0.42, 0.65, -0.15] }
    );

    // Officers
    const oType = backRankTypes[c];
    const pz8 = (7 - 3.5) * TILE_PITCH;
    const geomId = `g-${oType === 'r' ? 'rook' : oType === 'n' ? 'knight' : oType === 'b' ? 'bishop' : oType === 'q' ? 'queen' : 'king'}-body`;
    const scaleY = oType === 'r' ? 1.4 : oType === 'n' ? 1.3 : oType === 'b' ? 1.4 : oType === 'q' ? 1.55 : 1.68;

    nodes.push(
      { id: `unit_b_${oType}_${c}_root`, parent: 'board-group', translation: [px, 0.9, pz8] },
      { id: `unit_b_${oType}_${c}_body`, parent: `unit_b_${oType}_${c}_root`, geometry: geomId, material: 'm-red-armor', scale: [1.2, scaleY, 1.2], translation: [0, 0, 0] },
      { id: `unit_b_${oType}_${c}_trim`, parent: `unit_b_${oType}_${c}_root`, geometry: 'g-torus', material: 'm-gold-trim', scale: [0.45, 0.25, 0.45], translation: [0, scaleY * 0.95, 0] }
    );
  }

  // 9. Lighting, Environment & Post-Processing Setup
  const recipe = {
    format: '67js.scene',
    schemaVersion: 1,
    camera: {
      eye: [24, 28, 24],
      target: [0, 2.5, 0],
      fov: 42,
      near: 0.5,
      far: 300
    },
    environment: {
      setup: 'daylight',
      world: true,
      ground: false,
      ambientIntensity: 0.35,
      fillIntensity: 0.6,
      keyIntensity: 1.4,
      keyColor: [1.0, 0.94, 0.82],
      lightDirection: [0.6, 0.85, 0.4],
      skyTop: [0.35, 0.6, 0.95],
      skyBottom: [0.85, 0.92, 0.98],
      shadowCascades: 3
    },
    shadow: {
      distance: 80,
      extent: 45,
      near: 0.1,
      far: 90,
      target: [0, 0, 0]
    },
    effects: {
      ambientOcclusion: 0.85,
      ambientOcclusionRadius: 0.45,
      exposure: 1.15,
      saturation: 1.12,
      contrast: 1.08,
      temperature: 0.08,
      vignette: 0.18,
      bloom: {
        radius: 0.6,
        strength: 0.25,
        threshold: 2.2
      }
    },
    geometries,
    materials,
    nodes
  };

  return recipe;
}
