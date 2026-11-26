// =============================================================================
// REGNUM: CHESS ENGINE WRAPPER & MINIMAX AI
// =============================================================================
import { Chess } from 'chess.js';

const PIECE_VALS = { 'p': 100, 'n': 320, 'b': 330, 'r': 500, 'q': 900, 'k': 20000 };

const PST_PAWN = [
  0,  0,  0,  0,  0,  0,  0,  0,
  50, 50, 50, 50, 50, 50, 50, 50,
  10, 10, 20, 30, 30, 20, 10, 10,
  5,  5, 10, 25, 25, 10,  5,  5,
  0,  0,  0, 20, 20,  0,  0,  0,
  5, -5,-10,  0,  0,-10, -5,  5,
  5, 10, 10,-20,-20, 10, 10,  5,
  0,  0,  0,  0,  0,  0,  0,  0
];

export class ChessEngine {
  constructor() {
    this.chess = new Chess();
  }

  reset() {
    this.chess.reset();
  }

  turn() {
    return this.chess.turn(); // 'w' (Blue Kingdom) or 'b' (Red Kingdom)
  }

  inCheck() {
    return this.chess.inCheck();
  }

  isGameOver() {
    return this.chess.isGameOver();
  }

  isCheckmate() {
    return this.chess.isCheckmate();
  }

  isDraw() {
    return this.chess.isDraw();
  }

  history() {
    return this.chess.history({ verbose: true });
  }

  getLegalMoves(square) {
    return this.chess.moves({ square, verbose: true }).map(m => m.to);
  }

  getPiece(square) {
    return this.chess.get(square);
  }

  makeMove(from, to) {
    return this.chess.move({ from, to, promotion: 'q' });
  }

  evaluateBoard() {
    let score = 0;
    const board = this.chess.board();
    for (let r = 0; r < 8; r++) {
      for (let c = 0; c < 8; c++) {
        const piece = board[r][c];
        if (!piece) continue;
        let val = PIECE_VALS[piece.type];
        if (piece.type === 'p') {
          val += (piece.color === 'w' ? PST_PAWN[r * 8 + c] : PST_PAWN[(7 - r) * 8 + c]);
        }
        score += (piece.color === 'w' ? val : -val);
      }
    }
    return score;
  }

  computeAIMove() {
    const moves = this.chess.moves({ verbose: true });
    if (moves.length === 0) return null;

    let bestMove = null;
    let bestScore = Infinity; // Black wants to minimize score

    for (const m of moves) {
      this.chess.move(m);
      const score = this.evaluateBoard();
      this.chess.undo();
      if (score < bestScore) {
        bestScore = score;
        bestMove = m;
      }
    }

    return bestMove || moves[Math.floor(Math.random() * moves.length)];
  }
}
