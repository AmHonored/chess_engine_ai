"""
TEMPLATE FILE FOR CHESS AI PLAYERS
===================================

INSTRUCTIONS FOR STUDENTS:
1. Copy this file and rename it to player1.py OR player2.py
2. Change the class name to Player1 OR Player2 (matching the filename)
3. Implement the get_move() and evaluate() methods
4. The instructor will run the match using run_match.py

EXPECTED INPUTS/OUTPUTS:
=========================

1. get_move(board_state, time_limit) -> Move
   INPUT:
     - board_state: 8x8 list of strings representing the board
       Format: board_state[row][col] where:
       * 'P'/'p' = white/black pawn
       * 'R'/'r' = white/black rook
       * 'N'/'n' = white/black knight
       * 'B'/'b' = white/black bishop
       * 'Q'/'q' = white/black queen
       * 'K'/'k' = white/black king
       * '.' = empty square
       Rows 0-7, Cols 0-7 (row 0 = top, row 7 = bottom)
     - time_limit: float, maximum seconds to compute move
   
   EXAMPLE INPUT (starting position):
     board_state = [
         ['r', 'n', 'b', 'q', 'k', 'b', 'n', 'r'],  # row 0 (black back rank)
         ['p', 'p', 'p', 'p', 'p', 'p', 'p', 'p'],  # row 1 (black pawns)
         ['.', '.', '.', '.', '.', '.', '.', '.'],  # row 2
         ['.', '.', '.', '.', '.', '.', '.', '.'],  # row 3
         ['.', '.', '.', '.', '.', '.', '.', '.'],  # row 4
         ['.', '.', '.', '.', '.', '.', '.', '.'],  # row 5
         ['P', 'P', 'P', 'P', 'P', 'P', 'P', 'P'],  # row 6 (white pawns)
         ['R', 'N', 'B', 'Q', 'K', 'B', 'N', 'R']   # row 7 (white back rank)
     ]
     # Access pieces: board_state[6][4] = 'P' (white pawn on e2)
     #                board_state[0][4] = 'k' (black king on e8)
   
   OUTPUT:
     - Move object with:
       * from_pos: (row, col) tuple of starting square
       * to_pos: (row, col) tuple of ending square
       * promotion: Optional string ('Q', 'R', 'B', 'N') for pawn promotion
   
   EXAMPLE OUTPUT:
     # Moving white pawn from e2 (row 6, col 4) to e4 (row 4, col 4)
     Move(from_pos=(6, 4), to_pos=(4, 4), promotion=None)
     
     # Moving white knight from g1 (row 7, col 6) to f3 (row 5, col 5)
     Move(from_pos=(7, 6), to_pos=(5, 5), promotion=None)
     
     # Pawn promotion: moving pawn from a7 to a8, promoting to Queen
     Move(from_pos=(1, 0), to_pos=(0, 0), promotion='Q')

2. evaluate(board_state) -> float
   INPUT:
     - board_state: Same 8x8 list format as above
   
   OUTPUT:
     - float: Evaluation score where:
       * Positive = good for your AI
       * Negative = bad for your AI
       * Higher absolute value = stronger preference
       Typical range: -10000 to +10000
   
   EXAMPLE OUTPUTS:
     # Starting position (equal material, balanced)
     evaluate(starting_position) -> 0.0 or small value like 5.2
     
     # Your AI is up a pawn (material advantage)
     evaluate(board_with_extra_pawn) -> 100.0 to 150.0
     
     # Your AI is down a queen (major disadvantage)
     evaluate(board_missing_queen) -> -900.0 to -1000.0
     
     # Your AI is in checkmate (losing position)
     evaluate(checkmate_position) -> -20000.0 or very negative
     
     # Your AI has checkmated opponent (winning position)
     evaluate(winning_position) -> 20000.0 or very positive
     
     # Typical game positions (small advantages)
     evaluate(good_position) -> 50.0 to 200.0
     evaluate(bad_position) -> -50.0 to -200.0

EXAMPLE USAGE:
==============
- self.color: Your AI's color (Color.WHITE or Color.BLACK)
- self.max_depth: Maximum search depth (set in __init__)
- self.get_all_moves(board_state, color): Get all legal moves
- self.make_move(board_state, move): Apply a move and get new board
- ChessBoard(board_state): Create board object for helper methods
"""
import time
from typing import List
from base_ai import BaseAI, Color, Move
from chess_board import ChessBoard
from copy import deepcopy


class Player(BaseAI): 
    """
    Your custom chess AI player.
    
    Inherits from BaseAI which provides:
    - Helper methods: get_all_moves(), make_move(), is_game_over()
    - Properties: self.color, self.max_depth
    - Default evaluate() implementation
    
    You MUST implement:
    - get_move(): Your search algorithm (minimax, alpha-beta, etc.)
    - evaluate(): Your evaluation function (override the default)
    """
    
    def get_move(self, board_state: List[List[str]], time_limit: float) -> Move:
        """
        YOUR SEARCH ALGORITHM
        
        This is where you implement your move selection strategy.
        - Minimax with alpha-beta pruning
        
        Args:
            board_state: 8x8 list of strings (see format above)
            time_limit: Maximum time in seconds to compute move
        
        Returns:
            Move: The best move you found
        
        EXAMPLE OUTPUT:
            # If you decide to move a pawn from e2 to e4:
            return Move(from_pos=(6, 4), to_pos=(4, 4), promotion=None)
            
            # If you decide to castle kingside (king from e1 to g1):
            return Move(from_pos=(7, 4), to_pos=(7, 6), promotion=None)
            
            # If you promote a pawn to a queen:
            return Move(from_pos=(1, 0), to_pos=(0, 0), promotion='Q')
        """
        # TODO: Implement your search algorithm here
        
        return best_move
    
    def evaluate(self, board_state: List[List[str]]) -> float:
        """
        YOUR CUSTOM EVALUATION FUNCTION
        
        This is where you implement your chess strategy!
        Return positive values for positions that favor your AI.
        
        Args:
            board_state: 8x8 list of strings (see format above)
        
        Returns:
            float: Evaluation score (positive = good for your AI)
        
        EXAMPLE OUTPUTS:
            # Starting position (balanced)
            return 0.0  # or small value like 2.5
            
            # You have material advantage (e.g., up a pawn)
            return 120.0  # positive value
            
            # You have major advantage (e.g., up a queen)
            return 950.0  # large positive value
            
            # You are losing (e.g., down a rook)
            return -520.0  # negative value
            
            # You are in checkmate (losing)
            return -20000.0  # very negative
            
            # You checkmated opponent (winning)
            return 20000.0  # very positive
        
        EVALUATION IDEAS:
        =================
        1. Material count (piece values)
        2. Piece-square tables (positional values)
        3. Center control
        4. Piece mobility (number of legal moves)
        5. King safety
        6. Pawn structure (doubled, isolated, passed pawns)
        7. Piece coordination
        8. Control of key squares
        """
        
        score = 0.0
        # TODO: Implement your evaluation function here
        return score

class AIPlayer(Player):
    def __init__(self, color, depth):
      super().__init__(color, depth)
    def get_move(self, board_state: List[List[str]], time_limit: float) -> Move:

      def minimax(board_state: List[List[str]], move, move):
        depth = self.max_depth - 1
        if depth == 0:
          return self.evaluation_mobility(self, board_state)

        board_state = self.make_move(move)
        depth -= 1
        self.get_move(board_state, time_limit)
        max_eval += self.evaluation_mobility(self,board_state)
        return max_eval

      valid_moves = self.get_all_moves(board_state, self.color)
      best_move = None 
      best_score = None 
      for move in valid_moves:
        r = minimax(deepcopy(board_state), move)
        if r > best_score:
          best_move = move 
          best_score = r 

      return best_move
    
    # def evaluate(self, board_state: List[List[str]]) -> float: 
    #   valid_moves = self.get_all_moves(board_state, self.color)
    #   for move in valid_moves:
    #     b = deepcopy(board_state)
    #     b = self.make_move(b, move)
    #     best = 
    #     v = []
    #     for _ in range(depth - 1):
    #       v = self.get_all_moves(b, self.color)
    #       b = self.make_move(b , move)
        
    #   return 

    def evaluation_mobility(self , board_state: List[List[str]]) -> float:
      black_moves = self.get_all_moves(board_state, self.color)
      white_moves = self.get_all_moves(board_state, Color.WHITE if self.color == Color.BLACK else Color.BLACK)
      return black_moves - white_moves