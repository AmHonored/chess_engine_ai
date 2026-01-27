"""
Pygame GUI for the chess game.
Displays the board, and shows game state.
"""
import pygame
import sys
from typing import List, Tuple, Optional
from base_ai import Color, Move
from chess_board import ChessBoard
import chess


class ChessGUI:
    """Pygame-based GUI for chess game."""
    
    # Colors
    WHITE = (255, 255, 255)
    BLACK = (0, 0, 0)
    LIGHT_SQUARE = (180, 160, 130)  
    DARK_SQUARE = (80, 110, 60)     
    HIGHLIGHT = (255, 255, 0, 128)
    MOVE_HIGHLIGHT = (0, 255, 0, 128)
    SELECTED_HIGHLIGHT = (255, 200, 0, 180)
    CHECK_HIGHLIGHT = (255, 0, 0, 180)
    
    def __init__(self, board_size: int = 640):
        """
        Initialize the GUI.
        
        Args:
            board_size: Size of the chess board in pixels
        """
        pygame.init()
        self.board_size = board_size
        self.square_size = board_size // 8
        self.screen = pygame.display.set_mode((board_size + 300, board_size))
        pygame.display.set_caption("Chess AI Competition")
        self.clock = pygame.time.Clock()
        
        # Game state
        self.board = ChessBoard()
        self.selected_square = None
        self.possible_moves = []
        self.last_move = None
        self.game_over = False
        self.winner = None
        self.game_status = ""
        self.font_pieces = pygame.font.SysFont('segoeuisymbol', 56)
        self.font_medium = pygame.font.SysFont('arial', 28)
        self.font_small = pygame.font.SysFont('arial', 20)
        self.chess_board = chess.Board()
        
        # Piece symbols - Unicode chess symbols (U+2654 to U+265F)
        self.piece_symbols = {
            'K': '\u2654',  # White King
            'Q': '\u2655',  # White Queen
            'R': '\u2656',  # White Rook
            'B': '\u2657',  # White Bishop
            'N': '\u2658',  # White Knight
            'P': '\u2659',  # White Pawn
            'k': '\u265A',  # Black King
            'q': '\u265B',  # Black Queen
            'r': '\u265C',  # Black Rook
            'b': '\u265D',  # Black Bishop
            'n': '\u265E',  # Black Knight
            'p': '\u265F',  # Black Pawn
        }
        
        # Human interaction state
        self.selected_square = None
        self.valid_moves_for_selected = []

    def handle_click(self, pos: Tuple[int, int], current_color: Color) -> Optional[Move]:
        """
        Handle mouse click for human player.
        
        Args:
            pos: (x, y) tuple of mouse position
            current_color: Color of the human player
            
        Returns:
            Move object if a valid move is completed, None otherwise
        """
        x, y = pos
        col = x // self.square_size
        row = y // self.square_size
        
        # Check if click is inside board
        if not (0 <= row < 8 and 0 <= col < 8):
            return None
            
        clicked_square = (row, col)
        
        # Case 1: Selecting a piece
        if self.selected_square is None:
            piece = self.board.board[row][col]
            # Check if square has a piece of our color
            if piece != '.':
                is_white = piece.isupper()
                piece_color = Color.WHITE if is_white else Color.BLACK
                
                if piece_color == current_color:
                    self.selected_square = clicked_square
                    # Calculate valid moves for this piece
                    all_moves = self.board.get_all_moves(current_color)
                    self.possible_moves = [
                        m for m in all_moves 
                        if m.from_pos == clicked_square
                    ]
                    return None
        
        # Case 2: Moving a selected piece or changing selection
        else:
            # If clicked same square or another piece of same color, re-select
            piece = self.board.board[row][col]
            if piece != '.':
                is_white = piece.isupper()
                piece_color = Color.WHITE if is_white else Color.BLACK
                if piece_color == current_color:
                    self.selected_square = clicked_square
                    all_moves = self.board.get_all_moves(current_color)
                    self.possible_moves = [
                        m for m in all_moves 
                        if m.from_pos == clicked_square
                    ]
                    return None

            # Attempt to move
            for move in self.possible_moves:
                if move.to_pos == clicked_square:
                    # Move is valid!
                    # Reset selection
                    self.selected_square = None
                    self.possible_moves = []
                    return move
            
            # If we got here, it was an invalid move click (empty square or enemy piece that can't be taken)
            # Deselect
            self.selected_square = None
            self.possible_moves = []
            
        return None
    
    def board_to_chess_notation(self, row: int, col: int) -> str:
        """Convert board coordinates to chess notation (e.g., (0,0) -> 'a8')."""
        # Our board: row 0 = top (rank 8), row 7 = bottom (rank 1)
        # col 0 = left (file a), col 7 = right (file h)
        file_letter = chr(ord('a') + col)
        rank_number = 8 - row
        return file_letter + str(rank_number)
    
    def chess_notation_to_board(self, notation: str) -> Tuple[int, int]:
        """Convert chess notation to board coordinates (e.g., 'e4' -> (4,4))."""
        file_letter = notation[0]
        rank_number = int(notation[1])
        col = ord(file_letter) - ord('a')
        row = 8 - rank_number
        return (row, col)
    
    def update_board_state(self, board_state: List[List[str]]):
        """Update the displayed board state."""
        self.board = ChessBoard(board_state)
        self.selected_square = None
        self.possible_moves = []
    
    def set_last_move(self, move: Move):
        """Set the last move to highlight."""
        self.last_move = move
        
    def draw_board(self):
        """Draw the chess board."""
        for row in range(8):
            for col in range(8):
                x = col * self.square_size
                y = row * self.square_size
                
                # Square color
                is_light = (row + col) % 2 == 0
                color = self.LIGHT_SQUARE if is_light else self.DARK_SQUARE
                pygame.draw.rect(self.screen, color, (x, y, self.square_size, self.square_size))
                
                # Highlight last move
                if self.last_move:
                    if (row, col) == self.last_move.from_pos or (row, col) == self.last_move.to_pos:
                        highlight = pygame.Surface((self.square_size, self.square_size), pygame.SRCALPHA)
                        highlight.fill(self.MOVE_HIGHLIGHT)
                        self.screen.blit(highlight, (x, y))
                
                # Highlight selected square
                if self.selected_square == (row, col):
                    highlight = pygame.Surface((self.square_size, self.square_size), pygame.SRCALPHA)
                    highlight.fill(self.SELECTED_HIGHLIGHT)
                    self.screen.blit(highlight, (x, y))
                
                # Highlight possible moves
                for move in self.possible_moves:
                    if move.to_pos == (row, col):
                        highlight = pygame.Surface((self.square_size, self.square_size), pygame.SRCALPHA)
                        highlight.fill(self.MOVE_HIGHLIGHT)
                        self.screen.blit(highlight, (x, y))
                
                # Draw piece
                piece = self.board.board[row][col]
                if piece != '.':
                    self.draw_piece(x, y, piece)
    
    def draw_piece(self, x: int, y: int, piece: str):
        """Draw a chess piece using Unicode symbols."""
        # Get Unicode symbol for the piece
        symbol = self.piece_symbols.get(piece, '?')
        
        # Determine square color for contrast
        row = y // self.square_size
        col = x // self.square_size
        is_light = (row + col) % 2 == 0
        
        # Set piece color correctly:
        # White pieces (uppercase) should be white/light colored
        # Black pieces (lowercase) should be black/dark colored
        if piece.isupper():  # White pieces
            # White pieces: use white/light gray color
            # Use darker white on light squares, brighter white on dark squares for contrast
            piece_color = (220, 220, 220) if is_light else (255, 255, 255)
        else:  # Black pieces
            # Black pieces: use black/dark gray color
            # Use darker black on light squares, slightly lighter on dark squares for contrast
            piece_color = (20, 20, 20) if is_light else (40, 40, 40)
        text_surface = self.font_pieces.render(symbol, True, piece_color)
        # Center the piece on the square
        text_rect = text_surface.get_rect(center=(x + self.square_size // 2, 
                                                   y + self.square_size // 2))
        self.screen.blit(text_surface, text_rect)
    
    def draw_info_panel(self, current_color: Color, move_count: int, 
                       ai_info: str = "", time_taken: float = 0.0):
        """Draw the information panel on the right side."""
        panel_x = self.board_size + 10
        y_offset = 20
        
        # Draw background for info panel
        info_rect = pygame.Rect(panel_x - 5, 0, 290, self.board_size)
        pygame.draw.rect(self.screen, (245, 245, 245), info_rect)
        pygame.draw.rect(self.screen, self.BLACK, info_rect, 2)
        
        # Title

        title = self.font_medium.render("Chess AI Game", True, self.BLACK)
        self.screen.blit(title, (panel_x, y_offset))
        y_offset += 40
        
        # Current turn
        turn_text = f"Turn: {current_color.name}"
        turn_surface = self.font_small.render(turn_text, True, self.BLACK)
        self.screen.blit(turn_surface, (panel_x, y_offset))
        y_offset += 35
        
        # Move count

        move_text = f"Move: {move_count}"
        move_surface = self.font_small.render(move_text, True, self.BLACK)
        self.screen.blit(move_surface, (panel_x, y_offset))
        y_offset += 35
        
        # AI info
        if ai_info:
            try:
                # Wrap long text
                if len(ai_info) > 25:
                    ai_info = ai_info[:22] + "..."
                ai_surface = self.font_small.render(ai_info, True, self.BLACK)
                self.screen.blit(ai_surface, (panel_x, y_offset))
            except:
                pass
            y_offset += 35
        
        # Time taken
        if time_taken > 0:
            try:
                time_text = f"Time: {time_taken:.2f}s"
                time_surface = self.font_small.render(time_text, True, self.BLACK)
                self.screen.blit(time_surface, (panel_x, y_offset))
            except:
                pass
            y_offset += 35
        
        # Game status
        if self.game_over:
            y_offset += 20
            try:
                status_surface = self.font_medium.render("GAME OVER", True, (255, 0, 0))
                self.screen.blit(status_surface, (panel_x, y_offset))
            except:
                pass
            y_offset += 45
            
            if self.winner:
                try:
                    winner_text = f"Winner: {self.winner.name}"
                    winner_surface = self.font_medium.render(winner_text, True, self.BLACK)
                    self.screen.blit(winner_surface, (panel_x, y_offset))
                except:
                    pass
            else:
                try:
                    draw_surface = self.font_medium.render("Draw", True, self.BLACK)
                    self.screen.blit(draw_surface, (panel_x, y_offset))
                except:
                    pass
            y_offset += 35
            
            if self.game_status:
                try:
                    # Wrap long status text
                    status_text = self.game_status
                    if len(status_text) > 25:
                        status_text = status_text[:22] + "..."
                    reason_surface = self.font_small.render(status_text, True, self.BLACK)
                    self.screen.blit(reason_surface, (panel_x, y_offset))
                except:
                    pass
    
    def sync_with_chess_lib(self, chess_board: chess.Board):
        """Sync our GUI board with python-chess board."""
        self.chess_board = chess_board
    
    def set_game_over(self, is_over: bool, winner: Optional[Color] = None, status: str = ""):
        """Set the game over state."""
        self.game_over = is_over
        self.winner = winner
        self.game_status = status
    
    def update(self, current_color: Color, move_count: int, 
              ai_info: str = "", time_taken: float = 0.0):
        """Update and draw the GUI."""
        for event in pygame.event.get():
            if event.type == pygame.QUIT:
                return False
        
        self.screen.fill(self.WHITE)
        self.draw_board()
        self.draw_info_panel(current_color, move_count, ai_info, time_taken)
        pygame.display.flip()
        self.clock.tick(60)
        return True
    
    def quit(self):
        """Clean up and quit pygame."""
        pygame.quit()

