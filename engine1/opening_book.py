import os
from typing import List, Optional
import chess
import chess.polyglot
from base_ai import Move, Color


class OpeningBook:
    def __init__(self, book_path):
        self.reader = None
        self.book_path = None
        
        if book_path and os.path.exists(book_path):
            self.book_path = book_path
        
        if self.book_path:
            try:
                self.reader = chess.polyglot.MemoryMappedReader(self.book_path)
                print(f"Opening book loaded from: {self.book_path}")
            except Exception as e:
                print(f"Failed to load opening book from: {self.book_path} - {e}")
                self.reader = None
    
    def _board_to_chess(self, board_state: List[List[str]], color: Color) -> chess.Board:
        piece_map = {
            'P': 'P', 'R': 'R', 'N': 'N', 'B': 'B', 'Q': 'Q', 'K': 'K',
            'p': 'p', 'r': 'r', 'n': 'n', 'b': 'b', 'q': 'q', 'k': 'k',
        }
        
        fen_rows = []
        for row in board_state:
            fen_row = ""
            empty_count = 0
            for cell in row:
                if cell == '.' or cell == ' ':
                    empty_count += 1
                else:
                    if empty_count > 0:
                        fen_row += str(empty_count)
                        empty_count = 0
                    fen_row += piece_map.get(cell, '.')
            if empty_count > 0:
                fen_row += str(empty_count)
            fen_rows.append(fen_row)
        
        fen_board = "/".join(fen_rows)
        turn = 'w' if color == Color.WHITE else 'b'
        fen = f"{fen_board} {turn} KQkq - 0 1"
        
        try:
            return chess.Board(fen)
        except:
            return chess.Board()
    
    def _chess_move_to_move(self, chess_move: chess.Move) -> Move:
        from_row = 7 - (chess_move.from_square // 8)
        from_col = chess_move.from_square % 8
        to_row = 7 - (chess_move.to_square // 8)
        to_col = chess_move.to_square % 8
        
        promotion = None
        if chess_move.promotion:
            promo_map = {
                chess.QUEEN: 'Q',
                chess.ROOK: 'R',
                chess.BISHOP: 'B',
                chess.KNIGHT: 'N'
            }
            promotion = promo_map.get(chess_move.promotion)
        
        return Move((from_row, from_col), (to_row, to_col), promotion)
    
    def get_book_move(self, board_state: List[List[str]], color: Color) -> Optional[Move]:
        if not self.reader:
            return None
        
        try:
            chess_board = self._board_to_chess(board_state, color)
            entry = self.reader.find(chess_board)
            if entry:
                return self._chess_move_to_move(entry.move)
        except:
            pass
        
        return None
    
    def close(self):
        if self.reader:
            self.reader.close()
