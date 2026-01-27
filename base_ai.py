"""
Base AI class and interface for Chess AI players.
All AI implementations must inherit from BaseAI and implement get_move() and evaluate().

This file contains:
- Color: Enum for piece colors (WHITE, BLACK)
- Move: Class representing a chess move
- ChessAI: Abstract base class defining the interface
- BaseAI: Concrete base class with helper methods (students should inherit from this)
"""
from abc import ABC, abstractmethod
from typing import List, Tuple, Optional
from enum import Enum


class Color(Enum):
    """Represents the color of a chess piece/player."""
    WHITE = 1
    BLACK = 2


class Move:
    """Represents a chess move."""
    def __init__(self, from_pos: Tuple[int, int], to_pos: Tuple[int, int], 
                 promotion: Optional[str] = None):
        """
        Create a chess move.
        
        Args:
            from_pos: Starting position as (row, col) tuple (0-7)
            to_pos: Ending position as (row, col) tuple (0-7)
            promotion: Optional piece for pawn promotion ('Q', 'R', 'B', 'N')
        """
        self.from_pos = from_pos  # (row, col)
        self.to_pos = to_pos      # (row, col)
        self.promotion = promotion  # For pawn promotion: 'Q', 'R', 'B', 'N'
    
    def __repr__(self):
        return f"Move({self.from_pos} -> {self.to_pos})"


class ChessAI(ABC):
    """
    Abstract base class for Chess AI players.
    All AI implementations must inherit from this and implement all abstract methods.
    Students should inherit from BaseAI instead, which provides default implementations.
    """
    
    def __init__(self, color: Color, max_depth: int = 4):
        """
        Initialize the AI player.
        
        Args:
            color: The color this AI plays (WHITE or BLACK)
            max_depth: Maximum depth for minimax search
        """
        self.color = color
        self.max_depth = max_depth
    
    @abstractmethod
    def get_move(self, board_state: List[List[str]], time_limit: float) -> Move:
        """
        Get the next move from the AI.
        
        Args:
            board_state: 8x8 list representing the board state.
                       Each element is a string: 
                       - 'P'/'p' for pawns (white/black)
                       - 'R'/'r' for rooks
                       - 'N'/'n' for knights
                       - 'B'/'b' for bishops
                       - 'Q'/'q' for queens
                       - 'K'/'k' for kings
                       - '.' for empty square
            time_limit: Maximum time in seconds to compute the move
        
        Returns:
            Move: The chosen move
        """
        pass
    
    @abstractmethod
    def evaluate(self, board_state: List[List[str]]) -> float:
        """
        Evaluate the current board state from this AI's perspective.
        Positive values favor this AI, negative values favor the opponent.
        
        Args:
            board_state: 8x8 list representing the board state
        
        Returns:
            float: Evaluation score (positive = good for this AI, negative = bad)
        """
        pass
    
    @abstractmethod
    def get_all_moves(self, board_state: List[List[str]], 
                     color: Color) -> List[Move]:
        """
        Get all legal moves for a given color.
        
        Args:
            board_state: 8x8 list representing the board state
            color: The color to generate moves for
        
        Returns:
            List[Move]: List of all legal moves
        """
        pass
    
    @abstractmethod
    def make_move(self, board_state: List[List[str]], move: Move) -> List[List[str]]:
        """
        Apply a move to the board and return the new board state.
        Does not modify the original board.
        
        Args:
            board_state: 8x8 list representing the board state
            move: The move to apply
        
        Returns:
            List[List[str]]: New board state after the move
        """
        pass
    
    @abstractmethod
    def is_game_over(self, board_state: List[List[str]]) -> Tuple[bool, Optional[Color]]:
        """
        Check if the game is over and determine the winner if applicable.
        
        Args:
            board_state: 8x8 list representing the board state
        
        Returns:
            Tuple[bool, Optional[Color]]: (is_over, winner)
            - is_over: True if game is over
            - winner: Color of winner if checkmate, None if stalemate/draw
        """
        pass


class BaseAI(ChessAI):
    """
    Base AI class with helper methods.
    
    Students should inherit from this class and implement:
    - get_move(): How to select the best move (minimax, alpha-beta, etc.)
    - evaluate(): How to evaluate a board position
    
    This class provides default implementations for helper methods that students
    typically don't need to override.
    """
    
    def __init__(self, color: Color, max_depth: int = 4):
        """
        Initialize the AI.
        
        Args:
            color: The color this AI plays
            max_depth: Maximum depth for search (can be used by subclasses)
        """
        super().__init__(color, max_depth)
        self.nodes_evaluated = 0
        self.start_time = None
        self.time_limit = None
    
    def get_move(self, board_state: List[List[str]], time_limit: float) -> Move:
        """
        Get the next move from the AI.
        
        Students MUST override this method with their search algorithm
        (e.g., minimax, alpha-beta pruning).
        
        Default implementation: Returns first legal move (students should override!)
        
        Args:
            board_state: 8x8 list representing the board state
            time_limit: Maximum time in seconds to compute the move
        
        Returns:
            Move: The chosen move
        """
        # Default: return first legal move (students should override!)
        legal_moves = self.get_all_moves(board_state, self.color)
        if not legal_moves:
            raise ValueError("No legal moves available")
        return legal_moves[0]
    
    def evaluate(self, board_state: List[List[str]]) -> float:
        """
        Evaluate the board position from this AI's perspective.
        This method should be overridden by subclasses with custom evaluation.
        
        Args:
            board_state: Current board state (8x8 list of strings)
        
        Returns:
            float: Evaluation score (positive favors this AI)
        """
        # Default implementation - just material
        from chess_board import ChessBoard
        board = ChessBoard(board_state)
        score = 0.0
        
        piece_values = {
            'P': 100, 'p': -100,
            'N': 320, 'n': -320,
            'B': 330, 'b': -330,
            'R': 500, 'r': -500,
            'Q': 900, 'q': -900,
            'K': 20000, 'k': -20000
        }
    
        return score
    
    def get_all_moves(self, board_state: List[List[str]], color: Color) -> List[Move]:
        """
        Get all legal moves for a given color.
        
        Args:
            board_state: Current board state
            color: Color to get moves for
        
        Returns:
            List[Move]: All legal moves for the given color
        """
        from chess_board import ChessBoard
        board = ChessBoard(board_state)
        return board.get_all_moves(color)
    
    def make_move(self, board_state: List[List[str]], move: Move) -> List[List[str]]:
        """
        Apply a move to the board and return the new board state.
        
        Args:
            board_state: Current board state
            move: Move to apply
        
        Returns:
            List[List[str]]: New board state after the move
        """
        from chess_board import ChessBoard
        board = ChessBoard(board_state)
        new_board = board.make_move(move)
        return new_board.get_board()
    
    def is_game_over(self, board_state: List[List[str]]) -> Tuple[bool, Optional[Color]]:
        """
        Check if game is over.
        
        Args:
            board_state: Current board state
        
        Returns:
            Tuple[bool, Optional[Color]]: (is_over, winner)
            - is_over: True if game is over
            - winner: Color of winner if checkmate, None if stalemate/draw
        """
        from chess_board import ChessBoard
        board = ChessBoard(board_state)
        current_color = self.color
        
        if board.is_checkmate(current_color):
            winner = Color.BLACK if current_color == Color.WHITE else Color.WHITE
            return True, winner
        
        if board.is_stalemate(current_color):
            return True, None
        
        return False, None
