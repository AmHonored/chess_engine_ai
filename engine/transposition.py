from typing import Dict, Tuple, Optional, List
from base_ai import Move

EXACT = 0
LOWER_BOUND = 1
UPPER_BOUND = 2

class TranspositionTable:
    def __init__(self, max_size: int = 2000000):
        self.table: Dict[str, Tuple[int, float, Optional[Move], int]] = {}
        self.max_size = max_size
    
    def _board_to_key(self, board_state: List[List[str]]) -> tuple:
        # Convert to tuple of tuples for hashing. 
        # This is generally faster than string joining and is hashable.
        return tuple(tuple(row) for row in board_state)
    
    def store(self, board_state: List[List[str]], depth: int, score: float, 
              best_move: Optional[Move], flag: int):
        # Check size less frequently or just clear half when full
        if len(self.table) >= self.max_size:
            self.table.clear() # Clearing all is much faster than slicing keys
        
        key = self._board_to_key(board_state)
        existing = self.table.get(key)
        if existing is None or existing[0] <= depth:
            self.table[key] = (depth, score, best_move, flag)
    
    def lookup(self, board_state: List[List[str]], depth: int, alpha: float, beta: float) -> Tuple[Optional[float], Optional[Move]]:
        key = self._board_to_key(board_state)
        entry = self.table.get(key)
        
        if entry is None:
            return None, None
        
        stored_depth, score, best_move, flag = entry
        
        if stored_depth >= depth:
            if flag == EXACT:
                return score, best_move
            elif flag == LOWER_BOUND and score >= beta:
                return score, best_move
            elif flag == UPPER_BOUND and score <= alpha:
                return score, best_move
        
        return None, best_move
    
    def get_best_move(self, board_state: List[List[str]]) -> Optional[Move]:
        key = self._board_to_key(board_state)
        entry = self.table.get(key)
        if entry:
            return entry[2]
        return None
    
    def clear(self):
        self.table.clear()

