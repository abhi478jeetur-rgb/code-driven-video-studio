// =============================================================================
// REGNUM: GAME CONTROLLER & CHESS SYNC
// Coordinates Chess Rules, Units 3D Animation, Audio SFX, and HUD Elements
// =============================================================================

export class GameSyncController {
  constructor({
    engine,
    unitsManager,
    audioManager,
    onTurnChange,
    onMoveLogged,
    onGameOver,
    onBanner,
    minimapCanvas
  }) {
    this.engine = engine;
    this.units = unitsManager;
    this.audio = audioManager;

    this.onTurnChange = onTurnChange || (() => {});
    this.onMoveLogged = onMoveLogged || (() => {});
    this.onGameOver = onGameOver || (() => {});
    this.onBanner = onBanner || (() => {});
    this.minimapCanvas = minimapCanvas;

    this.gameMode = 'ai'; // 'ai' or 'pvp'
    this.selectedSquare = null;
    this.legalMoves = [];
    this.isBusy = false;

    if (this.minimapCanvas) {
      this.initMinimap();
    }
  }

  setMode(mode) {
    this.gameMode = mode;
    this.resetMatch();
  }

  resetMatch() {
    this.engine.reset();
    this.units.initPieces();
    this.selectedSquare = null;
    this.legalMoves = [];
    this.isBusy = false;

    this.renderMinimap();
    this.onTurnChange(this.engine.turn(), this.engine.inCheck());
  }

  initMinimap() {
    this.minimapCtx = this.minimapCanvas.getContext('2d');
    this.minimapCanvas.addEventListener('click', (e) => {
      if (this.isBusy) return;
      if (this.gameMode === 'ai' && this.engine.turn() === 'b') return;

      const rect = this.minimapCanvas.getBoundingClientRect();
      const clickX = e.clientX - rect.left;
      const clickY = e.clientY - rect.top;

      const col = Math.floor((clickX / rect.width) * 8);
      const row = 7 - Math.floor((clickY / rect.height) * 8); // White at bottom
      const file = String.fromCharCode(97 + col);
      const rank = row + 1;
      const square = `${file}${rank}`;

      this.handleSquareSelect(square);
    });
    this.renderMinimap();
  }

  handleSquareSelect(sq) {
    if (this.isBusy) return;
    const currentTurn = this.engine.turn();
    if (this.gameMode === 'ai' && currentTurn === 'b') return;

    if (this.selectedSquare) {
      if (this.legalMoves.includes(sq)) {
        // Execute Player Move
        this.executeMove(this.selectedSquare, sq);
        return;
      }
    }

    // Select piece if belonging to current player
    const piece = this.engine.getPiece(sq);
    if (piece && piece.color === currentTurn) {
      this.selectedSquare = sq;
      this.legalMoves = this.engine.getLegalMoves(sq);
    } else {
      this.selectedSquare = null;
      this.legalMoves = [];
    }
    this.renderMinimap();
  }

  executeMove(from, to) {
    if (this.isBusy) return;
    this.isBusy = true;

    const sourcePiece = this.engine.getPiece(from);
    const destPiece = this.engine.getPiece(to);
    const isCapture = !!destPiece;

    // Check if move is legal in chess engine
    const moveRes = this.engine.makeMove(from, to);
    if (!moveRes) {
      this.isBusy = false;
      return;
    }

    this.selectedSquare = null;
    this.legalMoves = [];
    this.renderMinimap();

    // Trigger Audio and Combat Banner
    if (isCapture) {
      this.onBanner('CLASH OF STEEL! ⚔️');
      this.audio.playSFX('capture');
    } else {
      this.audio.playSFX('move');
    }

    // Trigger 3D Unit March / Combat Animation
    this.units.startMove(
      from,
      to,
      isCapture,
      // On weapon impact
      () => {
        this.audio.playSFX('clash');
        this.audio.playSFX('defeat');
      },
      // On movement completion
      () => {
        this.onMoveLogged(moveRes);
        this.renderMinimap();

        // Check for Game Over conditions
        if (this.engine.isGameOver()) {
          this.isBusy = false;
          if (this.engine.isCheckmate()) {
            const winner = this.engine.turn() === 'w' ? 'Black (Red Kingdom)' : 'White (Blue Kingdom)';
            this.audio.playSFX('fanfare');
            this.onGameOver('CHECKMATE!', `${winner} has conquered the Colosseum!`);
          } else if (this.engine.isDraw()) {
            this.onGameOver('STALEMATE!', 'The battle ends in an honorable draw.');
          }
          return;
        }

        this.onTurnChange(this.engine.turn(), this.engine.inCheck());

        // AI Move Trigger
        if (this.gameMode === 'ai' && this.engine.turn() === 'b') {
          setTimeout(() => {
            this.triggerAIMove();
          }, 450);
        } else {
          this.isBusy = false;
        }
      }
    );
  }

  triggerAIMove() {
    const aiMove = this.engine.computeAIMove();
    if (aiMove) {
      this.isBusy = false;
      this.executeMove(aiMove.from, aiMove.to);
    } else {
      this.isBusy = false;
    }
  }

  renderMinimap() {
    if (!this.minimapCtx || !this.minimapCanvas) return;
    const ctx = this.minimapCtx;
    const w = this.minimapCanvas.width;
    const h = this.minimapCanvas.height;
    const tileSize = w / 8;

    const SYMBOLS = {
      'p': '♟', 'n': '♞', 'b': '♝', 'r': '♜', 'q': '♛', 'k': '♚'
    };

    ctx.clearRect(0, 0, w, h);

    for (let r = 0; r < 8; r++) {
      for (let c = 0; c < 8; c++) {
        const isLight = (r + c) % 2 === 1;
        const x = c * tileSize;
        const y = (7 - r) * tileSize; // White at bottom

        ctx.fillStyle = isLight ? '#d4af37' : '#2d1b16';
        ctx.fillRect(x, y, tileSize, tileSize);

        const file = String.fromCharCode(97 + c);
        const rank = r + 1;
        const sq = `${file}${rank}`;

        // Highlight selected square
        if (this.selectedSquare === sq) {
          ctx.fillStyle = 'rgba(56, 189, 248, 0.7)';
          ctx.fillRect(x, y, tileSize, tileSize);
        }

        // Highlight legal move dots
        if (this.legalMoves.includes(sq)) {
          ctx.fillStyle = 'rgba(34, 197, 94, 0.65)';
          ctx.beginPath();
          ctx.arc(x + tileSize / 2, y + tileSize / 2, tileSize * 0.22, 0, Math.PI * 2);
          ctx.fill();
        }

        // Render piece icon
        const p = this.engine.getPiece(sq);
        if (p) {
          ctx.font = `${Math.floor(tileSize * 0.75)}px sans-serif`;
          ctx.textAlign = 'center';
          ctx.textBaseline = 'middle';
          ctx.fillStyle = p.color === 'w' ? '#38bdf8' : '#ef4444';
          ctx.shadowColor = '#000';
          ctx.shadowBlur = 4;
          ctx.fillText(SYMBOLS[p.type] || '', x + tileSize / 2, y + tileSize / 2 + 1);
          ctx.shadowBlur = 0;
        }
      }
    }
  }
}
