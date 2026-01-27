"""
Game controller with GUI support.
Manages two AI players with pygame visualization.
"""
import time
from typing import Optional, Tuple
from base_ai import ChessAI, Color, Move
from chess_board import ChessBoard
from chess_gui import ChessGUI
import chess


class GameControllerGUI:
    """Controls the chess game between two AI players with GUI."""
    
    def __init__(self, white_ai: ChessAI, black_ai: ChessAI, 
                 time_per_move: float = 5.0, max_moves: int = 200):
        """
        Initialize the game controller.
        
        Args:
            white_ai: AI player for white pieces
            black_ai: AI player for black pieces
            time_per_move: Maximum time (seconds) allowed per move
            max_moves: Maximum number of moves before declaring a draw
        """
        self.white_ai = white_ai
        self.black_ai = black_ai
        self.time_per_move = time_per_move
        self.max_moves = max_moves
        self.board = ChessBoard()
        self.move_count = 0
        self.move_history = []
        
        # Python-chess board for validation and turn tracking
        self.chess_board = chess.Board()
        
        # Set reference board in ChessBoard to maintain turn state
        self.board.set_reference_chess_board(self.chess_board)
        
        # Initialize GUI
        self.gui = ChessGUI()
        self.gui.update_board_state(self.board.get_board())
    
    def get_current_ai(self) -> ChessAI:
        """Get the AI that should move next."""
        return self.white_ai if self.move_count % 2 == 0 else self.black_ai
    
    def get_current_color(self) -> Color:
        """Get the color that should move next."""
        return Color.WHITE if self.move_count % 2 == 0 else Color.BLACK
    
    def convert_move_to_chess_lib(self, move: Move) -> Optional[chess.Move]:
        """Convert our Move to python-chess Move."""
        try:
            from_row, from_col = move.from_pos
            to_row, to_col = move.to_pos
            
            from_square = chr(ord('a') + from_col) + str(8 - from_row)
            to_square = chr(ord('a') + to_col) + str(8 - to_row)
            
            uci = from_square + to_square
            if move.promotion:
                uci += move.promotion.lower()
            
            return chess.Move.from_uci(uci)
        except Exception:
            return None
    
    def request_move(self) -> Tuple[Optional[Move], float]:
        """
        Request a move from the current AI player.
        Uses threading to keep GUI responsive.
        
        Returns:
            Tuple of (Move, time_taken) or (None, 0.0) if failed
        """
        current_ai = self.get_current_ai()
        current_color = self.get_current_color()
        
        board_state = self.board.get_board()
        
        start_time = time.time()
        
        # Update GUI to show AI is thinking
        ai_info = f"{current_color.name} AI thinking..."
        self.gui.update(current_color, self.move_count + 1, ai_info)
        
        if "HumanPlayer" in str(type(current_ai).__name__):
            # Human player manages its own event loop, so run it on the main thread
            try:
                move = current_ai.get_move(board_state, self.time_per_move)
                elapsed_time = time.time() - start_time
                return move, elapsed_time
            except Exception as e:
                print(f"ERROR: HumanAI raised exception: {e}")
                return None, 0.0
        
        # For Bots, use threading to keep GUI responsive
        # Container for result from thread
        result = {'move': None, 'exception': None}
        
        def get_move_thread():
            try:
                result['move'] = current_ai.get_move(board_state, self.time_per_move)
            except Exception as e:
                result['exception'] = e

        import threading
        thread = threading.Thread(target=get_move_thread)
        thread.start()
        
        # specific loop to keep GUI alive while waiting
        while thread.is_alive():
            # Process events and draw
            if not self.gui.update(current_color, self.move_count + 1, ai_info):
                # User quit
                return None, 0.0
            
            # Sleep briefly to yield CPU
            time.sleep(0.01)
            
        thread.join()
        
        if result['exception']:
            print(f"ERROR: AI raised exception: {result['exception']}")
            return None, 0.0
            
        move = result['move']
        elapsed_time = time.time() - start_time
        
        if elapsed_time > self.time_per_move:
             print(f"WARNING: Move took {elapsed_time:.2f}s (exceeded {self.time_per_move}s limit)")
        
        return move, elapsed_time
    
    def apply_move(self, move: Move) -> bool:
        """
        Apply a move to the board if it's legal.
        
        Args:
            move: The move to apply
        
        Returns:
            True if move was applied successfully, False otherwise
        """
        current_color = self.get_current_color()
        legal_moves = self.board.get_all_moves(current_color)
        
        # Check if move is legal
        move_valid = False
        for legal_move in legal_moves:
            if (move.from_pos == legal_move.from_pos and 
                move.to_pos == legal_move.to_pos):
                move_valid = True
                break
        
        if not move_valid:
            print(f"ERROR: Illegal move attempted: {move}")
            return False
        
        # Validate with python-chess
        chess_move = self.convert_move_to_chess_lib(move)
        if chess_move and self.chess_board.is_legal(chess_move):
            self.chess_board.push(chess_move)
        
        # Apply the move
        self.board = self.board.make_move(move)
        self.move_history.append(move)
        self.move_count += 1
        
        # Sync ChessBoard with the reference chess_board to maintain turn state
        self.board.set_reference_chess_board(self.chess_board)
        
        # Update GUI
        self.gui.update_board_state(self.board.get_board())
        self.gui.set_last_move(move)
        self.gui.sync_with_chess_lib(self.chess_board)
        
        return True
    
    def is_game_over(self) -> Tuple[bool, Optional[Color], str]:
        """
        Check if the game is over using python-chess library.
        
        Returns:
            Tuple of (is_over, winner, reason)
        """
        # Use python-chess for game state validation
        if self.chess_board.is_checkmate():
            winner = Color.BLACK if self.chess_board.turn == chess.WHITE else Color.WHITE
            return True, winner, "checkmate"
        elif self.chess_board.is_stalemate():
            return True, None, "stalemate"
        elif self.chess_board.is_insufficient_material():
            return True, None, "insufficient material"
        elif self.chess_board.is_seventyfive_moves():
            return True, None, "75-move rule"
        elif self.chess_board.is_fivefold_repetition():
            return True, None, "fivefold repetition"
        
        # Fallback to our board check
        current_color = self.get_current_color()
        if self.board.is_checkmate(current_color):
            winner = Color.BLACK if current_color == Color.WHITE else Color.WHITE
            return True, winner, "checkmate"
        if self.board.is_stalemate(current_color):
            return True, None, "stalemate"
        
        # Check for move limit
        if self.move_count >= self.max_moves:
            return True, None, f"move limit reached ({self.max_moves} moves)"
        
        return False, None, ""
    
    def run_game(self):
        """Run the complete game with GUI until it ends."""
        while True:
            current_color = self.get_current_color()
            
            # Update GUI
            if not self.gui.update(current_color, self.move_count + 1):
                break
            
            # Check if game is over
            is_over, winner, reason = self.is_game_over()
            
            if is_over:
                self.gui.set_game_over(True, winner, reason)
                # Keep GUI open to show result
                for _ in range(300):  # ~5 seconds at 60 FPS
                    if not self.gui.update(current_color, self.move_count, 
                                         f"Game Over: {reason}"):
                        break
                    time.sleep(0.016)  # ~60 FPS
                break
            
            # Request move from current AI
            move, time_taken = self.request_move()
            
            if move is None:
                # AI failed to provide a move
                current_color = self.get_current_color()
                winner = Color.BLACK if current_color == Color.WHITE else Color.WHITE
                self.gui.set_game_over(True, winner, f"{current_color.name} failed to provide a move")
                for _ in range(300):
                    if not self.gui.update(current_color, self.move_count):
                        break
                    time.sleep(0.016)
                break
            
            # Show move info
            current_color = self.get_current_color()
            ai_name = self.get_current_ai().__class__.__name__
            ai_info = f"{current_color.name} ({ai_name}) - {time_taken:.2f}s"
            
            # Update GUI to show move being made
            for _ in range(30):  # Brief pause to show move
                if not self.gui.update(current_color, self.move_count + 1, ai_info):
                    break
                time.sleep(0.016)
            
            # Apply the move
            if not self.apply_move(move):
                # Illegal move
                current_color = self.get_current_color()
                winner = Color.BLACK if current_color == Color.WHITE else Color.WHITE
                self.gui.set_game_over(True, winner, f"{current_color.name} made an illegal move")
                for _ in range(300):
                    if not self.gui.update(current_color, self.move_count):
                        break
                    time.sleep(0.016)
                break
            
            # Small delay between moves for visibility
            time.sleep(0.3)
        
        self.gui.quit()

