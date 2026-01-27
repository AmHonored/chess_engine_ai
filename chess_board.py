"""
Chess board representation and game logic.
Handles move validation, move generation, and game state checking.
Uses python-chess library for accurate move generation.
"""
from typing import List, Tuple, Optional
from base_ai import Color, Move
import chess


class ChessBoard:
    """Represents a chess board and handles game logic."""
    
    # Piece values for evaluation
    PIECE_VALUES = {
        'P': 100, 'p': -100,
        'N': 320, 'n': -320,
        'B': 330, 'b': -330,
        'R': 500, 'r': -500,
        'Q': 900, 'q': -900,
        'K': 20000, 'k': -20000
    }
    
    # Piece mapping for python-chess
    PIECE_MAP = {
        'P': (chess.PAWN, chess.WHITE),
        'R': (chess.ROOK, chess.WHITE),
        'N': (chess.KNIGHT, chess.WHITE),
        'B': (chess.BISHOP, chess.WHITE),
        'Q': (chess.QUEEN, chess.WHITE),
        'K': (chess.KING, chess.WHITE),
        'p': (chess.PAWN, chess.BLACK),
        'r': (chess.ROOK, chess.BLACK),
        'n': (chess.KNIGHT, chess.BLACK),
        'b': (chess.BISHOP, chess.BLACK),
        'q': (chess.QUEEN, chess.BLACK),
        'k': (chess.KING, chess.BLACK),
    }
    
    # Promotion mapping
    PROMOTION_MAP = {
        chess.QUEEN: 'Q',
        chess.ROOK: 'R',
        chess.BISHOP: 'B',
        chess.KNIGHT: 'N'
    }
    
    def __init__(self, initial_state: Optional[List[List[str]]] = None):
        """
        Initialize the chess board.
        
        Args:
            initial_state: Optional 8x8 board state. If None, creates standard starting position.
        """
        if initial_state:
            self.board = [row[:] for row in initial_state]  # Deep copy
        else:
            self.board = self._create_initial_board()
        
        # Reference board for maintaining turn and game state
        self._reference_chess_board = None
    
    def _create_initial_board(self) -> List[List[str]]:
        """Create the standard chess starting position."""
        board = [['.' for _ in range(8)] for _ in range(8)]
        # Place pawns
        for col in range(8):
            board[1][col] = 'p'
            board[6][col] = 'P'
        # Place other pieces
        pieces = ['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r']
        for col in range(8):
            board[0][col] = pieces[col]
            board[7][col] = pieces[col].upper()
        return board
    
    def get_board(self) -> List[List[str]]:
        """Get a copy of the current board state."""
        return [row[:] for row in self.board]
    
    def is_valid_position(self, row: int, col: int) -> bool:
        """Check if a position is within board bounds."""
        return 0 <= row < 8 and 0 <= col < 8
    
    def get_piece_color(self, piece: str) -> Optional[Color]:
        """Get the color of a piece."""
        if piece == '.':
            return None
        return Color.WHITE if piece.isupper() else Color.BLACK
    
    def get_all_moves(self, color: Color) -> List[Move]:
        """Get all legal moves for a given color using python-chess."""
        # Build python-chess board from current state
        chess_board = self._board_to_chess_board()
        chess_color = chess.WHITE if color == Color.WHITE else chess.BLACK
        
        # Set turn from reference board if available, otherwise use requested color
        if self._reference_chess_board is not None:
            chess_board.turn = self._reference_chess_board.turn
        else:
            chess_board.turn = chess_color
        
        # Convert python-chess moves to our Move format
        legal_moves = []
        for chess_move in chess_board.legal_moves:
            from_row = 7 - (chess_move.from_square // 8)
            from_col = chess_move.from_square % 8
            to_row = 7 - (chess_move.to_square // 8)
            to_col = chess_move.to_square % 8
            promotion = self.PROMOTION_MAP.get(chess_move.promotion) if chess_move.promotion else None
            
            legal_moves.append(Move((from_row, from_col), (to_row, to_col), promotion))
        
        return legal_moves
    
    def _board_to_chess_board(self) -> chess.Board:
        """Convert our board representation to python-chess board."""
        # Build board manually by placing pieces
        chess_board = chess.Board()
        chess_board.clear()
        
        # Place pieces on the board
        for row in range(8):
            for col in range(8):
                piece = self.board[row][col]
                if piece != '.':
                    square = chess.square(col, 7 - row)
                    piece_type, piece_color = self.PIECE_MAP[piece]
                    chess_board.set_piece_at(square, chess.Piece(piece_type, piece_color))
        
        # Copy game state from reference board if available
        if self._reference_chess_board is not None:
            self._copy_game_state(chess_board, self._reference_chess_board)
        
        return chess_board
    
    def _copy_game_state(self, target: chess.Board, source: chess.Board):
        """Copy game state (turn, castling, en passant, move counters) from source to target."""
        target.turn = source.turn
        target.castling_rights = source.castling_rights
        target.ep_square = source.ep_square
        target.halfmove_clock = source.halfmove_clock
        target.fullmove_number = source.fullmove_number
    
    def set_reference_chess_board(self, chess_board: chess.Board):
        """Set a reference python-chess board to sync turn and game state."""
        self._reference_chess_board = chess_board
    
    def _apply_move(self, move: Move):
        """Apply a move to the board (modifies board in place)."""
        from_row, from_col = move.from_pos
        to_row, to_col = move.to_pos
        
        piece = self.board[from_row][from_col]
        self.board[to_row][to_col] = piece
        self.board[from_row][from_col] = '.'
        
        # Handle pawn promotion
        if piece.upper() == 'P':
            if (piece.isupper() and to_row == 0) or (piece.islower() and to_row == 7):
                promotion = move.promotion if move.promotion else 'Q'
                self.board[to_row][to_col] = promotion.upper() if piece.isupper() else promotion.lower()
    
    def make_move(self, move: Move) -> 'ChessBoard':
        """Apply a move and return a new board state."""
        new_board = ChessBoard(self.get_board())
        # Copy reference board if available (for turn tracking)
        if self._reference_chess_board is not None:
            new_board.set_reference_chess_board(self._reference_chess_board)
        new_board._apply_move(move)
        return new_board
    
    def _is_in_check(self, color: Color) -> bool:
        """Check if the king of the given color is in check using python-chess."""
        chess_board = self._board_to_chess_board()
        chess_color = chess.WHITE if color == Color.WHITE else chess.BLACK
        # Set turn from reference board if available
        if self._reference_chess_board is not None:
            chess_board.turn = self._reference_chess_board.turn
        else:
            chess_board.turn = chess_color
        return chess_board.is_check() and chess_board.turn == chess_color
    
    def is_checkmate(self, color: Color) -> bool:
        """Check if the given color is in checkmate."""
        if not self._is_in_check(color):
            return False
        # If in check and no legal moves, it's checkmate
        return len(self.get_all_moves(color)) == 0
    
    def is_stalemate(self, color: Color) -> bool:
        """Check if the given color is in stalemate."""
        if self._is_in_check(color):
            return False
        # If not in check but no legal moves, it's stalemate
        return len(self.get_all_moves(color)) == 0
    

