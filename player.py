import time
import random
import os
from typing import List, Optional, Tuple
import chess
import chess.syzygy
from base_ai import BaseAI, Color, Move
from engine.psqt import evaluate_board, get_piece_value_mg, get_phase
from engine.opening_book import OpeningBook
from engine.transposition import TranspositionTable, EXACT, LOWER_BOUND, UPPER_BOUND


class Player(BaseAI):
    def __init__(self, color: Color, max_depth: int = 4):
        super().__init__(color, max_depth)
        self.max_depth = max_depth
        self.opening_book = OpeningBook("Cerebellum3Merge.bin")
        self.tt = TranspositionTable()
        self.start_time = 0.0
        self.time_limit = 0.0
        self.nodes_searched = 0
        self.checkmate_score = 100000
        self.mate_threshold = 99000
        self.quiescence_depth = 4
        self.null_move_r = 2
        self.max_killer_depth = 64
        self.killer_moves = [[None, None] for _ in range(self.max_killer_depth)]
        self.lmr_threshold = 3
        self.lmr_depth_threshold = 3
        self.futility_margin = 200
        self.reverse_futility_margin = 300
        self.syzygy_path = None 
        self.syzygy_pieces = 6

    def get_move(self, board_state: List[List[str]], time_limit: float) -> Optional[Move]:
        self.start_time = time.time()
        self.time_limit = time_limit * 0.95
        self.nodes_searched = 0
        self.killer_moves = [[None, None] for _ in range(self.max_killer_depth)]
        
        valid_moves = self.get_all_moves(board_state, self.color)
        if not valid_moves:
            return None
        
        book_move = self.opening_book.get_book_move(board_state, self.color)
        if book_move:
            for move in valid_moves:
                if move.from_pos == book_move.from_pos and move.to_pos == book_move.to_pos:
                    return move
        
        if len(valid_moves) == 1:
            return valid_moves[0]
        
        best_move = valid_moves[0]
        prev_score = 0
        
        depth = 1
        while not self._time_up():
            current_best_move = None
            current_best_score = float('-inf')
            
            if depth > 2:
                aspiration_window = 50
                alpha = prev_score - aspiration_window
                beta = prev_score + aspiration_window
            else:
                alpha = float('-inf')
                beta = float('inf')
            
            
            tt_move = self.tt.get_best_move(board_state)
            ordered_moves = self._order_moves(board_state, valid_moves, depth, tt_move)
            
            for i, move in enumerate(ordered_moves):
                if self._time_up():
                    break
                
                new_board = self.make_move(board_state, move)
                score = -self._negamax(new_board, depth - 1, -beta, -alpha, False, True)
                
                if depth > 2:
                    if score >= beta:
                        beta = float('inf')
                        score = -self._negamax(new_board, depth - 1, -beta, -alpha, False, True)
                    elif score <= alpha:
                        if i == 0:
                        if i == 0:
                            alpha = float('-inf')
                            score = -self._negamax(new_board, depth - 1, -beta, -alpha, False, True)
                
                if score > current_best_score:
                    current_best_score = score
                    current_best_move = move
                
                alpha = max(alpha, score)
            
            if current_best_move is not None and not self._time_up():
                best_move = current_best_move
                best_score = current_best_score
                prev_score = best_score
                self.tt.store(board_state, depth, best_score, best_move, 0) 
            
            depth += 1
        
        return best_move
    
    def _time_up(self) -> bool:
        return time.time() - self.start_time >= self.time_limit
    
    def _negamax(self, board_state: List[List[str]], depth: int, 
                 alpha: float, beta: float, is_maximizing: bool,
                 allow_null: bool = True) -> float:
        self.nodes_searched += 1
        
        if self._time_up():
            return self.evaluate(board_state) if is_maximizing else -self.evaluate(board_state)
        
        alpha_orig = alpha
        tt_val, tt_move = self.tt.lookup(board_state, depth, alpha, beta)
        if tt_val is not None:
             if depth <= 0:
                 pass
             else:
                 return tt_val

        current_color = self.color if is_maximizing else self._opponent_color()
        
        in_check = self._is_in_check(board_state, current_color)
        
        moves = self.get_all_moves(board_state, current_color)
        
        if not moves:
            if in_check:
                return -self.checkmate_score - depth
            return 0
        
        if depth <= 0:
            return self._quiescence(board_state, self.quiescence_depth, alpha, beta, is_maximizing)
        
        if (depth <= 3 and 
            not in_check and 
            not self._is_endgame(board_state)):
            static_eval = self.evaluate(board_state) if is_maximizing else -self.evaluate(board_state)
            if static_eval - self.reverse_futility_margin * depth >= beta:
                return static_eval
        
        if (allow_null and 
            depth >= self.null_move_r + 1 and 
            not in_check and
            not self._is_endgame(board_state)):
            
            stand_pat = self.evaluate(board_state) if is_maximizing else -self.evaluate(board_state)
            
            if stand_pat >= beta:
                null_score = -self._negamax(
                    board_state,
                    depth - 1 - self.null_move_r,
                    -beta,
                    -beta + 1,
                    not is_maximizing,
                    False
                )
                
                if null_score >= beta:
                    return beta
        
        
        ordered_moves = self._order_moves(board_state, moves, depth, tt_move)
        
        best_score = float('-inf')
        best_move = None
        moves_searched = 0
        
        for move in ordered_moves:
            if self._time_up():
                break
            
            new_board = self.make_move(board_state, move)
            
            
            to_r, to_c = move.to_pos
            is_capture = board_state[to_r][to_c] not in ['.', ' ']
            
            reduction = 0
            
            is_tt_move = (tt_move is not None and 
                          move.from_pos == tt_move.from_pos and 
                          move.to_pos == tt_move.to_pos)
            
            if (moves_searched >= self.lmr_threshold and 
                depth >= self.lmr_depth_threshold and
                not in_check and
                not is_capture and
                not move.promotion and
                not is_tt_move):
                reduction = 1
                if moves_searched >= 6:
                    reduction = 2
            
            
            if reduction > 0:
                score = -self._negamax(new_board, depth - 1 - reduction, -beta, -alpha, not is_maximizing, True)
                
                if score > alpha:
                    score = -self._negamax(new_board, depth - 1, -beta, -alpha, not is_maximizing, True)
            else:
                score = -self._negamax(new_board, depth - 1, -beta, -alpha, not is_maximizing, True)
            
            moves_searched += 1
            
            if score > self.mate_threshold:
                score -= 1
            elif score < -self.mate_threshold:
                score += 1
            
            if score > best_score:
                best_score = score
                best_move = move
            
            alpha = max(alpha, score)
            
            if alpha >= beta:
                self._store_killer(move, depth, board_state)
                break
        
        
        if not self._time_up():
            flag = EXACT
            if best_score <= alpha_orig:
                flag = UPPER_BOUND
            elif best_score >= beta:
                flag = LOWER_BOUND
            
            self.tt.store(board_state, depth, best_score, best_move, flag)

        return best_score
    
    def _is_endgame(self, board_state: List[List[str]]) -> bool:
        major_pieces = 0
        for row in board_state:
            for piece in row:
                if piece in 'QRqr':
                    major_pieces += 1
        return major_pieces <= 2
    
    def _quiescence(self, board_state: List[List[str]], depth: int,
                    alpha: float, beta: float, is_maximizing: bool) -> float:
        self.nodes_searched += 1
        
        if self._time_up():
            return self.evaluate(board_state) if is_maximizing else -self.evaluate(board_state)
        
        stand_pat = self.evaluate(board_state) if is_maximizing else -self.evaluate(board_state)
        
        if depth <= 0:
            return stand_pat
        
        if stand_pat >= beta:
            return beta
        
        alpha = max(alpha, stand_pat)
        
        
        delta_margin = 1100  
        if stand_pat + delta_margin < alpha:
            return alpha
        
        current_color = self.color if is_maximizing else self._opponent_color()
        moves = self.get_all_moves(board_state, current_color)
        
        captures = self._get_captures(board_state, moves)
        captures = self._order_captures(board_state, captures)
        
        for move in captures:
            if self._time_up():
                break
            
            
            to_r, to_c = move.to_pos
            target_piece = board_state[to_r][to_c]
            capture_value = get_piece_value_mg(target_piece)
            
            
            if stand_pat + capture_value + 200 < alpha:
                continue
            
            new_board = self.make_move(board_state, move)
            score = -self._quiescence(new_board, depth - 1, -beta, -alpha, not is_maximizing)
            
            if score >= beta:
                return beta
            
            alpha = max(alpha, score)
        
        return alpha
    
    def _get_captures(self, board_state: List[List[str]], moves: List[Move]) -> List[Move]:
        captures = []
        for move in moves:
            to_r, to_c = move.to_pos
            target = board_state[to_r][to_c]
            if target != '.' and target != ' ':
                captures.append(move)
        return captures
    
    def _store_killer(self, move: Move, depth: int, board_state: List[List[str]]):
        if depth >= self.max_killer_depth:
            return
        
        to_r, to_c = move.to_pos
        target = board_state[to_r][to_c]
        if target != '.' and target != ' ':
            return
        
        if self.killer_moves[depth][0] is not None:
            if (self.killer_moves[depth][0].from_pos == move.from_pos and 
                self.killer_moves[depth][0].to_pos == move.to_pos):
                return
        
        self.killer_moves[depth][1] = self.killer_moves[depth][0]
        self.killer_moves[depth][0] = move
    
    def _is_killer(self, move: Move, depth: int) -> int:
        if depth >= self.max_killer_depth:
            return 0
        
        if self.killer_moves[depth][0] is not None:
            if (self.killer_moves[depth][0].from_pos == move.from_pos and 
                self.killer_moves[depth][0].to_pos == move.to_pos):
                return 2
        
        if self.killer_moves[depth][1] is not None:
            if (self.killer_moves[depth][1].from_pos == move.from_pos and 
                self.killer_moves[depth][1].to_pos == move.to_pos):
                return 1
        
        return 0
    
    def _order_moves(self, board_state: List[List[str]], moves: List[Move], depth: int = 0, tt_move: Optional[Move] = None) -> List[Move]:
        scored_moves = []
        piece_count = self._count_pieces(board_state)
        is_opening = piece_count >= 24
        
        for move in moves:
            score = 0
            from_r, from_c = move.from_pos
            to_r, to_c = move.to_pos
            
            moving_piece = board_state[from_r][from_c]
            target_piece = board_state[to_r][to_c]
            
            if tt_move and move.from_pos == tt_move.from_pos and move.to_pos == tt_move.to_pos:
                score = 20000
            elif target_piece != '.' and target_piece != ' ':
                victim_value = get_piece_value_mg(target_piece)
                attacker_value = get_piece_value_mg(moving_piece)
                score = 10000 + victim_value - attacker_value // 100
            else:
                killer_bonus = self._is_killer(move, depth)
                if killer_bonus == 2:
                    score = 9000
                elif killer_bonus == 1:
                    score = 8000
            
            piece_type = moving_piece.upper()
            
            if piece_type == 'P':
                if move.promotion:
                    score += 9500
                elif (self.color == Color.WHITE and to_r <= 1) or \
                        (self.color == Color.BLACK and to_r >= 6):
                    score += 200
                if is_opening:
                    score -= 300
            elif piece_type == 'N':
                if is_opening:
                    if (self.color == Color.WHITE and from_r == 7) or \
                       (self.color == Color.BLACK and from_r == 0):
                        score += 400
                    if 2 <= to_r <= 5 and 2 <= to_c <= 5:
                        score += 200
            elif piece_type == 'B':
                if is_opening:
                    if (self.color == Color.WHITE and from_r == 7) or \
                       (self.color == Color.BLACK and from_r == 0):
                        score += 350
                    if 2 <= to_r <= 5 and 2 <= to_c <= 5:
                        score += 150
            elif piece_type == 'R':
                if is_opening:
                    if (self.color == Color.WHITE and from_r == 7) or \
                       (self.color == Color.BLACK and from_r == 0):
                        score += 250
            elif piece_type == 'K':
                if is_opening:
                    if abs(to_c - from_c) == 2:
                        score += 600
            
            if 2 <= to_r <= 5 and 2 <= to_c <= 5:
                if piece_type != 'P':
                    score += 100
                else:
                    score += 30
            
            scored_moves.append((score, random.random(), move))
        
        scored_moves.sort(key=lambda x: (-x[0], x[1]))
        return [m[2] for m in scored_moves]
    
    def _order_captures(self, board_state: List[List[str]], captures: List[Move]) -> List[Move]:
        scored = []
        for move in captures:
            from_r, from_c = move.from_pos
            to_r, to_c = move.to_pos
            
            moving_piece = board_state[from_r][from_c]
            target_piece = board_state[to_r][to_c]
            
            victim_value = get_piece_value_mg(target_piece)
            attacker_value = get_piece_value_mg(moving_piece)
            score = victim_value - attacker_value // 100
            
            scored.append((score, random.random(), move))
        
        scored.sort(key=lambda x: (-x[0], x[1]))
        return [m[2] for m in scored]
    
    def _opponent_color(self) -> Color:
        return Color.BLACK if self.color == Color.WHITE else Color.WHITE
    
    def _is_in_check(self, board_state: List[List[str]], color: Color) -> bool:
        king_char = 'K' if color == Color.WHITE else 'k'
        king_pos = None
        
        for r in range(8):
            for c in range(8):
                if board_state[r][c] == king_char:
                    king_pos = (r, c)
                    break
            if king_pos:
                break
        
        if not king_pos:
            return True
        
        opponent_color = Color.BLACK if color == Color.WHITE else Color.WHITE
        opponent_moves = self.get_all_moves(board_state, opponent_color)
        
        for move in opponent_moves:
            if move.to_pos == king_pos:
                return True
        
        return False
        
    def _count_pieces(self, board_state: List[List[str]]) -> int:
        count = 0
        for row in board_state:
            for piece in row:
                if piece != '.' and piece != ' ':
                    count += 1
        return count
    
    def _board_to_chess(self, board_state: List[List[str]]) -> chess.Board:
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
                    fen_row += piece_map.get(cell, '')
            if empty_count > 0:
                fen_row += str(empty_count)
            fen_rows.append(fen_row)
        
        fen_board = "/".join(fen_rows)
        turn = 'w' if self.color == Color.WHITE else 'b'
        fen = f"{fen_board} {turn} - - 0 1"
        
        try:
            return chess.Board(fen)
        except:
            return chess.Board()
    # later use
    def _probe_syzygy(self, board_state: List[List[str]]) -> Optional[float]:
        if not self.syzygy_path:
            return None
        
        piece_count = self._count_pieces(board_state)
        if piece_count > self.syzygy_pieces:
            return None
        
        try:
            chess_board = self._board_to_chess(board_state)
            with chess.syzygy.open_tablebase(self.syzygy_path) as tablebase:
                dtz = tablebase.probe_dtz(chess_board)
                return float(dtz)
        except (chess.syzygy.MissingTableError, KeyError, Exception):
            return None
    
    def evaluate(self, board_state: List[List[str]]) -> float:
        return evaluate_board(board_state, self.color)
