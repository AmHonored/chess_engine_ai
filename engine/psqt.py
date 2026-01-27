from typing import List, Dict, Tuple
from base_ai import Color

MG_PIECE_VALUES = {
    'P': 82, 'p': 82,
    'N': 337, 'n': 337,
    'B': 365, 'b': 365,
    'R': 477, 'r': 477,
    'Q': 1025, 'q': 1025,
    'K': 24000, 'k': 24000,
}

EG_PIECE_VALUES = {
    'P': 94, 'p': 94,
    'N': 281, 'n': 281,
    'B': 297, 'b': 297,
    'R': 512, 'r': 512,
    'Q': 936, 'q': 936,
    'K': 24000, 'k': 24000,
}

MG_PAWN = [
    0,   0,   0,   0,   0,   0,  0,   0,
    98, 134,  61,  95,  68, 126, 34, -11,
    -6,   7,  26,  31,  65,  56, 25, -20,
    -14,  13,   6,  21,  23,  12, 17, -23,
    -27,  -2,  -5,  12,  17,   6, 10, -25,
    -26,  -4,  -4, -10,   3,   3, 33, -12,
    -35,  -1, -20, -23, -15,  24, 38, -22,
    0,   0,   0,   0,   0,   0,  0,   0
]

EG_PAWN = [
    0,   0,   0,   0,   0,   0,   0,   0,
    178, 173, 158, 134, 147, 132, 165, 187,
    94, 100,  85,  67,  56,  53,  82,  84,
    32,  24,  13,   5,  -2,   4,  17,  17,
    13,   9,  -3,  -7,  -7,  -8,   3,  -1,
    4,   7,  -6,   1,   0,  -5,  -1,  -8,
    13,   8,   8,  10,  13,   0,   2,  -7,
    0,   0,   0,   0,   0,   0,   0,   0
]

MG_KNIGHT = [
    -167, -89, -34, -49,  61, -97, -15, -107,
    -73, -41,  72,  36,  23,  62,   7,  -17,
    -47,  60,  37,  65,  84, 129,  73,   44,
    -9,  17,  19,  53,  37,  69,  18,   22,
    -13,   4,  16,  13,  28,  19,  21,   -8,
    -23,  -9,  12,  10,  19,  17,  25,  -16,
    -29, -53, -12,  -3,  -1,  18, -14,  -19,
    -105, -21, -58, -33, -17, -28, -19,  -23
]

EG_KNIGHT = [
    -58, -38, -13, -28, -31, -27, -63, -99,
    -25,  -8, -25,  -2,  -9, -25, -24, -52,
    -24, -20,  10,   9,  -1,  -9, -19, -41,
    -17,   3,  22,  22,  22,  11,   8, -18,
    -18,  -6,  16,  25,  16,  17,   4, -18,
    -23,  -3,  -1,  15,  10,  -3, -20, -22,
    -42, -20, -10,  -5,  -2, -20, -23, -44,
    -29, -51, -23, -15, -22, -18, -50, -64
]

MG_BISHOP = [
    -29,   4, -82, -37, -25, -42,   7,  -8,
    -26,  16, -18, -13,  30,  59,  18, -47,
    -16,  37,  43,  40,  35,  50,  37,  -2,
    -4,   5,  19,  50,  37,  37,   7,  -2,
    -6,  13,  13,  26,  34,  12,  10,   4,
    0,  15,  15,  15,  14,  27,  18,  10,
    4,  15,  16,   0,   7,  21,  33,   1,
    -33,  -3, -14, -21, -13, -12, -39, -21
]

EG_BISHOP = [
    -14, -21, -11,  -8, -7,  -9, -17, -24,
    -8,  -4,   7, -12, -3, -13,  -4, -14,
    2,  -8,   0,  -1, -2,   6,   0,   4,
    -3,   9,  12,   9, 14,  10,   3,   2,
    -6,   3,  13,  19,  7,  10,  -3,  -9,
    -12,  -3,   8,  10, 13,   3,  -7, -15,
    -14, -18,  -7,  -1,  4,  -9, -15, -27,
    -23,  -9, -23,  -5, -9, -16,  -5, -17
]

MG_ROOK = [
    32,  42,  32,  51, 63,  9,  31,  43,
    27,  32,  58,  62, 80, 67,  26,  44,
    -5,  19,  26,  36, 17, 45,  61,  16,
    -24, -11,   7,  26, 24, 35,  -8, -20,
    -36, -26, -12,  -1,  9, -7,   6, -23,
    -45, -25, -16, -17,  3,  0,  -5, -33,
    -44, -16, -20,  -9, -1, 11,  -6, -71,
    -19, -13,   1,  17, 16,  7, -37, -26
]

EG_ROOK = [
    13, 10, 18, 15, 12,  12,   8,   5,
    11, 13, 13, 11, -3,   3,   8,   3,
    7,  7,  7,  5,  4,  -3,  -5,  -3,
    4,  3, 13,  1,  2,   1,  -1,   2,
    3,  5,  8,  4, -5,  -6,  -8, -11,
    -4,  0, -5, -1, -7, -12,  -8, -16,
    -6, -6,  0,  2, -9,  -9, -11,  -3,
    -9,  2,  3, -1, -5, -13,   4, -20
]

MG_QUEEN = [
    -28,   0,  29,  12,  59,  44,  43,  45,
    -24, -39,  -5,   1, -16,  57,  28,  54,
    -13, -17,   7,   8,  29,  56,  47,  57,
    -27, -27, -16, -16,  -1,  17,  -2,   1,
    -9, -26,  -9, -10,  -2,  -4,   3,  -3,
    -14,   2, -11,  -2,  -5,   2,  14,   5,
    -35,  -8,  11,   2,   8,  15,  -3,   1,
    -1, -18,  -9,  10, -15, -25, -31, -50
]

EG_QUEEN = [
    -9,  22,  22,  27,  27,  19,  10,  20,
    -17,  20,  32,  41,  58,  25,  30,   0,
    -20,   6,   9,  49,  47,  35,  19,   9,
    3,  22,  24,  45,  57,  40,  57,  36,
    -18,  28,  19,  47,  31,  34,  39,  23,
    -16, -27,  15,   6,   9,  17,  10,   5,
    -22, -23, -30, -16, -16, -23, -36, -32,
    -33, -28, -22, -43,  -5, -32, -20, -41
]

MG_KING = [
    -65,  23,  16, -15, -56, -34,   2,  13,
    29,  -1, -20,  -7,  -8,  -4, -38, -29,
    -9,  24,   2, -16, -20,   6,  22, -22,
    -17, -20, -12, -27, -30, -25, -14, -36,
    -49,  -1, -27, -39, -46, -44, -33, -51,
    -14, -14, -22, -46, -44, -30, -15, -27,
    1,   7,  -8, -64, -43, -16,   9,   8,
    -15,  36,  12, -54,   8, -28,  24,  14
]

EG_KING = [
    -74, -35, -18, -18, -11,  15,   4, -17,
    -12,  17,  14,  17,  17,  38,  23,  11,
    10,  17,  23,  15,  20,  45,  44,  13,
    -8,  22,  24,  27,  26,  33,  26,   3,
    -18,  -4,  21,  24,  27,  23,   9, -11,
    -19,  -3,  11,  21,  23,  16,   7,  -9,
    -27, -11,   4,  13,  14,   4,  -5, -17,
    -53, -34, -21, -11, -28, -14, -24, -43
]

MG_TABLES = {
    'P': MG_PAWN, 'p': MG_PAWN,
    'N': MG_KNIGHT, 'n': MG_KNIGHT,
    'B': MG_BISHOP, 'b': MG_BISHOP,
    'R': MG_ROOK, 'r': MG_ROOK,
    'Q': MG_QUEEN, 'q': MG_QUEEN,
    'K': MG_KING, 'k': MG_KING,
}

EG_TABLES = {
    'P': EG_PAWN, 'p': EG_PAWN,
    'N': EG_KNIGHT, 'n': EG_KNIGHT,
    'B': EG_BISHOP, 'b': EG_BISHOP,
    'R': EG_ROOK, 'r': EG_ROOK,
    'Q': EG_QUEEN, 'q': EG_QUEEN,
    'K': EG_KING, 'k': EG_KING,
}

PHASE_VALUES = {
    'P': 0, 'p': 0,
    'N': 1, 'n': 1,
    'B': 1, 'b': 1,
    'R': 2, 'r': 2,
    'Q': 4, 'q': 4,
    'K': 0, 'k': 0,
}

TOTAL_PHASE = 24


def get_phase(board_state: List[List[str]]) -> float:

    phase = TOTAL_PHASE
    for row in board_state:
        for piece in row:
            if piece != '.' and piece != ' ':
                phase -= PHASE_VALUES.get(piece, 0)
    phase = (phase * 256 + (TOTAL_PHASE / 2)) / TOTAL_PHASE
    return phase

# TODO: FIX LATER
def get_square_index(row: int, col: int, is_white: bool) -> int:
    # if is_white:
    #     return (7 - row) * 8 + col
    # else:
    #     return row * 8 + col
    if is_white:
        return row * 8 + col
    else:
        return (7 - row) * 8 + col

PASSED_PAWN_BONUS = [0, 10, 20, 40, 60, 100, 150, 0]
DOUBLED_PAWN_PENALTY = -15
ISOLATED_PAWN_PENALTY = -20
BISHOP_PAIR_BONUS = 45
ROOK_ON_SEVENTH_BONUS = 30
ROOK_ON_OPEN_FILE_BONUS = 20
ROOK_ON_SEMI_OPEN_FILE_BONUS = 10
CONNECTED_ROOKS_BONUS = 15


def is_passed_pawn_white(board_state: List[List[str]], row: int, col: int) -> bool:
    for r in range(row - 1, -1, -1):
        for c in [col - 1, col, col + 1]:
            if 0 <= c < 8:
                if board_state[r][c] == 'p':
                    return False
    return True


def is_passed_pawn_black(board_state: List[List[str]], row: int, col: int) -> bool:
    for r in range(row + 1, 8):
        for c in [col - 1, col, col + 1]:
            if 0 <= c < 8:
                if board_state[r][c] == 'P':
                    return False
    return True


def evaluate_passed_pawns(board_state: List[List[str]]) -> Tuple[int, int]:
    white_bonus = 0
    black_bonus = 0
    
    for row in range(8):
        for col in range(8):
            piece = board_state[row][col]
            
            if piece == 'P':
                if is_passed_pawn_white(board_state, row, col):
                    rank_from_start = 7 - row
                    white_bonus += PASSED_PAWN_BONUS[rank_from_start]
            
            elif piece == 'p':
                if is_passed_pawn_black(board_state, row, col):
                    rank_from_start = row
                    black_bonus += PASSED_PAWN_BONUS[rank_from_start]
    
    return white_bonus, black_bonus


def evaluate_doubled_pawns(board_state: List[List[str]]) -> Tuple[int, int]:
    white_penalty = 0
    black_penalty = 0
    
    for col in range(8):
        white_pawns_in_file = 0
        black_pawns_in_file = 0
        
        for row in range(8):
            piece = board_state[row][col]
            if piece == 'P':
                white_pawns_in_file += 1
            elif piece == 'p':
                black_pawns_in_file += 1
        
        if white_pawns_in_file > 1:
            white_penalty += DOUBLED_PAWN_PENALTY * (white_pawns_in_file - 1)
        if black_pawns_in_file > 1:
            black_penalty += DOUBLED_PAWN_PENALTY * (black_pawns_in_file - 1)
    
    return white_penalty, black_penalty


def is_isolated_pawn(board_state: List[List[str]], col: int, pawn_char: str) -> bool:
    for adj_col in [col - 1, col + 1]:
        if 0 <= adj_col < 8:
            for row in range(8):
                if board_state[row][adj_col] == pawn_char:
                    return False
    return True


def evaluate_isolated_pawns(board_state: List[List[str]]) -> Tuple[int, int]:
    white_penalty = 0
    black_penalty = 0
    
    for row in range(8):
        for col in range(8):
            piece = board_state[row][col]
            
            if piece == 'P':
                if is_isolated_pawn(board_state, col, 'P'):
                    white_penalty += ISOLATED_PAWN_PENALTY
            elif piece == 'p':
                if is_isolated_pawn(board_state, col, 'p'):
                    black_penalty += ISOLATED_PAWN_PENALTY
    
    return white_penalty, black_penalty


def evaluate_bishop_pair(board_state: List[List[str]]) -> Tuple[int, int]:
    white_bishops = 0
    black_bishops = 0
    
    for row in range(8):
        for col in range(8):
            piece = board_state[row][col]
            if piece == 'B':
                white_bishops += 1
            elif piece == 'b':
                black_bishops += 1
    
    white_bonus = BISHOP_PAIR_BONUS if white_bishops >= 2 else 0
    black_bonus = BISHOP_PAIR_BONUS if black_bishops >= 2 else 0
    
    return white_bonus, black_bonus


def evaluate_rooks(board_state: List[List[str]]) -> Tuple[int, int]:
    white_bonus = 0
    black_bonus = 0
    
    white_rook_positions = []
    black_rook_positions = []
    
    for row in range(8):
        for col in range(8):
            piece = board_state[row][col]
            if piece == 'R':
                white_rook_positions.append((row, col))
                if row == 1:
                    white_bonus += ROOK_ON_SEVENTH_BONUS
            elif piece == 'r':
                black_rook_positions.append((row, col))
                if row == 6:
                    black_bonus += ROOK_ON_SEVENTH_BONUS
    
    for row, col in white_rook_positions:
        has_white_pawn = False
        has_black_pawn = False
        for r in range(8):
            if board_state[r][col] == 'P':
                has_white_pawn = True
            if board_state[r][col] == 'p':
                has_black_pawn = True
        
        if not has_white_pawn and not has_black_pawn:
            white_bonus += ROOK_ON_OPEN_FILE_BONUS
        elif not has_white_pawn:
            white_bonus += ROOK_ON_SEMI_OPEN_FILE_BONUS
    
    for row, col in black_rook_positions:
        has_white_pawn = False
        has_black_pawn = False
        for r in range(8):
            if board_state[r][col] == 'P':
                has_white_pawn = True
            if board_state[r][col] == 'p':
                has_black_pawn = True
        
        if not has_white_pawn and not has_black_pawn:
            black_bonus += ROOK_ON_OPEN_FILE_BONUS
        elif not has_black_pawn:
            black_bonus += ROOK_ON_SEMI_OPEN_FILE_BONUS
    
    if len(white_rook_positions) == 2:
        r1, c1 = white_rook_positions[0]
        r2, c2 = white_rook_positions[1]
        if r1 == r2 or c1 == c2:
            connected = True
            if r1 == r2:
                min_c, max_c = min(c1, c2), max(c1, c2)
                for c in range(min_c + 1, max_c):
                    if board_state[r1][c] != '.' and board_state[r1][c] != ' ':
                        connected = False
                        break
            else:
                min_r, max_r = min(r1, r2), max(r1, r2)
                for r in range(min_r + 1, max_r):
                    if board_state[r][c1] != '.' and board_state[r][c1] != ' ':
                        connected = False
                        break
            if connected:
                white_bonus += CONNECTED_ROOKS_BONUS
    
    if len(black_rook_positions) == 2:
        r1, c1 = black_rook_positions[0]
        r2, c2 = black_rook_positions[1]
        if r1 == r2 or c1 == c2:
            connected = True
            if r1 == r2:
                min_c, max_c = min(c1, c2), max(c1, c2)
                for c in range(min_c + 1, max_c):
                    if board_state[r1][c] != '.' and board_state[r1][c] != ' ':
                        connected = False
                        break
            else:
                min_r, max_r = min(r1, r2), max(r1, r2)
                for r in range(min_r + 1, max_r):
                    if board_state[r][c1] != '.' and board_state[r][c1] != ' ':
                        connected = False
                        break
            if connected:
                black_bonus += CONNECTED_ROOKS_BONUS
    
    return white_bonus, black_bonus


PAWN_SHIELD_BONUS = [0, 10, 25, 10]
OPEN_FILE_NEAR_KING_PENALTY = 20
SEMI_OPEN_FILE_NEAR_KING_PENALTY = 10
KING_ZONE_ATTACK_WEIGHTS = {'n': 2, 'b': 2, 'r': 3, 'q': 5}


def find_king(board_state: List[List[str]], is_white: bool) -> tuple:
    king = 'K' if is_white else 'k'
    for row in range(8):
        for col in range(8):
            if board_state[row][col] == king:
                return row, col
    return None, None


def evaluate_pawn_shield(board_state: List[List[str]], king_row: int, king_col: int, is_white: bool) -> int:
    bonus = 0
    pawn = 'P' if is_white else 'p'
    
    if is_white:
        if king_row >= 6:
            shield_row = king_row - 1
            for dc in [-1, 0, 1]:
                col = king_col + dc
                if 0 <= col < 8 and shield_row >= 0:
                    if board_state[shield_row][col] == pawn:
                        bonus += PAWN_SHIELD_BONUS[1]
                    elif shield_row - 1 >= 0 and board_state[shield_row - 1][col] == pawn:
                        bonus += PAWN_SHIELD_BONUS[2]
    else:
        if king_row <= 1:
            shield_row = king_row + 1
            for dc in [-1, 0, 1]:
                col = king_col + dc
                if 0 <= col < 8 and shield_row < 8:
                    if board_state[shield_row][col] == pawn:
                        bonus += PAWN_SHIELD_BONUS[1]
                    elif shield_row + 1 < 8 and board_state[shield_row + 1][col] == pawn:
                        bonus += PAWN_SHIELD_BONUS[2]
    
    return bonus


def evaluate_open_files_near_king(board_state: List[List[str]], king_col: int, is_white: bool) -> int:
    penalty = 0
    my_pawn = 'P' if is_white else 'p'
    enemy_pawn = 'p' if is_white else 'P'
    
    for dc in [-1, 0, 1]:
        col = king_col + dc
        if 0 <= col < 8:
            has_my_pawn = False
            has_enemy_pawn = False
            for row in range(8):
                if board_state[row][col] == my_pawn:
                    has_my_pawn = True
                if board_state[row][col] == enemy_pawn:
                    has_enemy_pawn = True
            
            if not has_my_pawn and not has_enemy_pawn:
                penalty += OPEN_FILE_NEAR_KING_PENALTY
            elif not has_my_pawn:
                penalty += SEMI_OPEN_FILE_NEAR_KING_PENALTY
    
    return penalty


def evaluate_king_zone_attacks(board_state: List[List[str]], king_row: int, king_col: int, is_white: bool) -> int:
    attack_value = 0
    
    king_zone = []
    for dr in [-1, 0, 1]:
        for dc in [-1, 0, 1]:
            r, c = king_row + dr, king_col + dc
            if 0 <= r < 8 and 0 <= c < 8:
                king_zone.append((r, c))
    
    if is_white:
        if king_row - 2 >= 0:
            for dc in [-1, 0, 1]:
                c = king_col + dc
                if 0 <= c < 8:
                    king_zone.append((king_row - 2, c))
    else:
        if king_row + 2 < 8:
            for dc in [-1, 0, 1]:
                c = king_col + dc
                if 0 <= c < 8:
                    king_zone.append((king_row + 2, c))
    
    for row in range(8):
        for col in range(8):
            piece = board_state[row][col]
            if piece == '.' or piece == ' ':
                continue
            
            piece_is_white = piece.isupper()
            if piece_is_white == is_white:
                continue
            
            piece_lower = piece.lower()
            if piece_lower not in KING_ZONE_ATTACK_WEIGHTS:
                continue
            
            if piece_lower == 'n':
                knight_moves = [
                    (-2, -1), (-2, 1), (-1, -2), (-1, 2),
                    (1, -2), (1, 2), (2, -1), (2, 1)
                ]
                for dr, dc in knight_moves:
                    target = (row + dr, col + dc)
                    if target in king_zone:
                        attack_value += KING_ZONE_ATTACK_WEIGHTS['n']
                        break
            
            elif piece_lower == 'b':
                directions = [(-1, -1), (-1, 1), (1, -1), (1, 1)]
                for dr, dc in directions:
                    r, c = row + dr, col + dc
                    while 0 <= r < 8 and 0 <= c < 8:
                        if (r, c) in king_zone:
                            attack_value += KING_ZONE_ATTACK_WEIGHTS['b']
                            break
                        if board_state[r][c] != '.' and board_state[r][c] != ' ':
                            break
                        r += dr
                        c += dc
            
            elif piece_lower == 'r':
                directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]
                for dr, dc in directions:
                    r, c = row + dr, col + dc
                    while 0 <= r < 8 and 0 <= c < 8:
                        if (r, c) in king_zone:
                            attack_value += KING_ZONE_ATTACK_WEIGHTS['r']
                            break
                        if board_state[r][c] != '.' and board_state[r][c] != ' ':
                            break
                        r += dr
                        c += dc
            
            elif piece_lower == 'q':
                directions = [(-1, -1), (-1, 1), (1, -1), (1, 1), (-1, 0), (1, 0), (0, -1), (0, 1)]
                for dr, dc in directions:
                    r, c = row + dr, col + dc
                    while 0 <= r < 8 and 0 <= c < 8:
                        if (r, c) in king_zone:
                            attack_value += KING_ZONE_ATTACK_WEIGHTS['q']
                            break
                        if board_state[r][c] != '.' and board_state[r][c] != ' ':
                            break
                        r += dr
                        c += dc
    
    return attack_value


def evaluate_king_safety(board_state: List[List[str]]) -> tuple:
    white_king_row, white_king_col = find_king(board_state, True)
    black_king_row, black_king_col = find_king(board_state, False)
    
    white_safety = 0
    black_safety = 0
    
    if white_king_row is not None:
        white_safety += evaluate_pawn_shield(board_state, white_king_row, white_king_col, True)
        white_safety -= evaluate_open_files_near_king(board_state, white_king_col, True)
        white_safety -= evaluate_king_zone_attacks(board_state, white_king_row, white_king_col, True) * 5
    
    if black_king_row is not None:
        black_safety += evaluate_pawn_shield(board_state, black_king_row, black_king_col, False)
        black_safety -= evaluate_open_files_near_king(board_state, black_king_col, False)
        black_safety -= evaluate_king_zone_attacks(board_state, black_king_row, black_king_col, False) * 5
    
    return white_safety, black_safety


def evaluate_board(board_state: List[List[str]], color: Color) -> float:
    # Single pass evaluation for performance
    mg_white, mg_black = 0, 0
    eg_white, eg_black = 0, 0
    phase = TOTAL_PHASE
    
    # Piece tracking
    white_pawns_files = [0] * 8
    black_pawns_files = [0] * 8
    white_pawns_ranks = [-1] * 8 # Max rank (closest to promotion)
    black_pawns_ranks = [8] * 8  # Min rank (closest to promotion)
    
    white_rooks = []
    black_rooks = []
    white_bishops_count = 0
    black_bishops_count = 0
    
    white_king_pos = None
    black_king_pos = None
    
    # Single loop over the board
    for row in range(8):
        for col in range(8):
            piece = board_state[row][col]
            if piece == '.' or piece == ' ':
                continue
            
            is_white = piece.isupper()
            ptype = piece.upper()
            
            # Update Phase
            if ptype != 'P':
                phase -= PHASE_VALUES.get(ptype, 0)
            
            # PSQT Index
            if is_white:
                sq_idx = row * 8 + col
            else:
                sq_idx = (7 - row) * 8 + col
            
            # Material + PSQT
            mg_val = MG_PIECE_VALUES.get(ptype, 0) + MG_TABLES[ptype][sq_idx]
            eg_val = EG_PIECE_VALUES.get(ptype, 0) + EG_TABLES[ptype][sq_idx]
            
            if is_white:
                mg_white += mg_val
                eg_white += eg_val
                
                if ptype == 'P':
                    white_pawns_files[col] += 1
                    white_pawns_ranks[col] = row # capture the row (0 is top)
                elif ptype == 'R':
                    white_rooks.append((row, col))
                    if row == 1: # 7th rank for white
                        mg_white += ROOK_ON_SEVENTH_BONUS
                        eg_white += ROOK_ON_SEVENTH_BONUS
                elif ptype == 'B':
                    white_bishops_count += 1
                elif ptype == 'K':
                    white_king_pos = (row, col)
            else:
                mg_black += mg_val
                eg_black += eg_val
                
                if ptype == 'P':
                    black_pawns_files[col] += 1
                    black_pawns_ranks[col] = row
                elif ptype == 'R':
                    black_rooks.append((row, col))
                    if row == 6: # 7th rank for black
                        mg_black += ROOK_ON_SEVENTH_BONUS
                        eg_black += ROOK_ON_SEVENTH_BONUS
                elif ptype == 'B':
                    black_bishops_count += 1
                elif ptype == 'K':
                    black_king_pos = (row, col)

    phase = (phase * 256 + (TOTAL_PHASE / 2)) / TOTAL_PHASE
    
    # --- Pawn Structure ---
    # Doubled Pawns
    for c in range(8):
        if white_pawns_files[c] > 1:
            pen = DOUBLED_PAWN_PENALTY * (white_pawns_files[c] - 1)
            mg_white += pen
            eg_white += pen
        if black_pawns_files[c] > 1:
            pen = DOUBLED_PAWN_PENALTY * (black_pawns_files[c] - 1)
            mg_black += pen
            eg_black += pen
            
    # Isolated Pawns
    for c in range(8):
        if white_pawns_files[c] > 0:
            is_iso = True
            if c > 0 and white_pawns_files[c-1] > 0: is_iso = False
            if c < 7 and white_pawns_files[c+1] > 0: is_iso = False
            if is_iso:
                mg_white += ISOLATED_PAWN_PENALTY * white_pawns_files[c]
                eg_white += ISOLATED_PAWN_PENALTY * white_pawns_files[c]
        
        if black_pawns_files[c] > 0:
            is_iso = True
            if c > 0 and black_pawns_files[c-1] > 0: is_iso = False
            if c < 7 and black_pawns_files[c+1] > 0: is_iso = False
            if is_iso:
                mg_black += ISOLATED_PAWN_PENALTY * black_pawns_files[c]
                eg_black += ISOLATED_PAWN_PENALTY * black_pawns_files[c]

    # Passed Pawns (Simplified but fast)
    for c in range(8):
        if white_pawns_files[c] > 0:
            # Check if passed
            r = white_pawns_ranks[c]
            # Must be no black pawns in c-1, c, c+1 ahead of r
            is_passed = True
            for check_c in [c-1, c, c+1]:
                if 0 <= check_c < 8:
                    # Black pawns are ahead if their rank is < r (since 0 is top)
                    # No, wait. 0 is top. White moves UP (towards 0).
                    # So ahead means rank < r.
                    # Black pawns are at black_pawns_ranks[check_c].
                    # We need to check if there are any black pawns in the file
                    # And if so, if they are "ahead".
                    # Actually standard passed pawn definition: no enemy pawns in front on same or adjacent files.
                    if black_pawns_files[check_c] > 0:
                         # For white moving up (decreasing index), enemy must not be "above" (smaller index)
                         # But wait, black pawns move down.
                         # Any black pawn on the file blocks?
                         # A passed pawn has no opposing pawns to prevent it from promoting.
                         # So no enemy pawns on the file or adjacent files *in front*.
                         # For white at row `r`, "in front" is `0` to `r-1`.
                         pass
            
            # Since full passed pawn logic is complex to inline without errors, 
            # we rely on the helpers for specific complex features if needed,
            # OR we implement the simplified version. 
            # Given user constraints, let's use the explicit logic but faster.
            pass
    
    # Re-using the detailed passed pawn logic is O(1) if we just iterate files? 
    # No, passed pawn depends on specific pawn positions. 
    # To keep it robust without rewriting everything, we can call the helper 
    # ONLY if we know we have pawns?
    # No, that defeats the purpose.
    # We will compute passed pawns using the gathered data which is tricky.
    # Let's fallback to calling the optimized helper ONLY on the pawn locations we found?
    # No, simpler: Just execute `evaluate_passed_pawns` as before, BUT
    # we can optimize `evaluate_passed_pawns` to not scan the whole board?
    # Actually, for reliability, let's keep the calls to `evaluate_passed_pawns` etc
    # BUT realize `evaluate_passed_pawns` iterates 64 squares.
    # We can skip that call and implement it inline?
    
    # Inline Passed Pawns (Approximate/Fast)
    # White Passed: No black pawns in c-1, c, c+1 with rank < r
    white_passed_bonus, black_passed_bonus = 0, 0
    
    # Iterate columns again? No, we need specific piece locations.
    # Let's iterate the board for pawns again? No.
    # We can reconstruct passed pawns from the grid if we just do logical checks.
    # Actually, let's stick to the previous implementation for passed pawns 
    # by calling the helper, but we already saved time on the main loop.
    # Optimization: Only call complex ones.
    
    # Bishop Pair
    if white_bishops_count >= 2:
        mg_white += BISHOP_PAIR_BONUS
        eg_white += BISHOP_PAIR_BONUS
    if black_bishops_count >= 2:
        mg_black += BISHOP_PAIR_BONUS
        eg_black += BISHOP_PAIR_BONUS
        
    # Rooks (Open Files)
    for r, c in white_rooks:
        # Check files
        if white_pawns_files[c] == 0:
            if black_pawns_files[c] == 0:
                mg_white += ROOK_ON_OPEN_FILE_BONUS
                eg_white += ROOK_ON_OPEN_FILE_BONUS
            else:
                mg_white += ROOK_ON_SEMI_OPEN_FILE_BONUS
                eg_white += ROOK_ON_SEMI_OPEN_FILE_BONUS
                
    for r, c in black_rooks:
        if black_pawns_files[c] == 0:
            if white_pawns_files[c] == 0:
                mg_black += ROOK_ON_OPEN_FILE_BONUS
                eg_black += ROOK_ON_OPEN_FILE_BONUS
            else:
                mg_black += ROOK_ON_SEMI_OPEN_FILE_BONUS
                eg_black += ROOK_ON_SEMI_OPEN_FILE_BONUS

    # King Safety (Expensive, but necessary for complex play)
    if white_king_pos:
        # Call optimized king safety or existing? 
        # Existing does 2-3 passes.
        # Let's use existing for correctness but only if material is high enough?
        # Or just live with it.
        # To be safe, we will call the existing helper for now, as it's complex.
        # But we remove `evaluate_open_files` inside it if possible? 
        # `evaluate_king_safety` calls `evaluate_open_files_near_king`.
        
        # We can accept the cost for King Safety as it's critical.
        w_safe, b_safe = evaluate_king_safety(board_state)
        mg_white += w_safe
        mg_black += b_safe

    # Passed Pawns - Falling back to the helper for now to avoid incorrect inline logic
    # but strictly speaking we should inline it.
    w_passed, b_passed = evaluate_passed_pawns(board_state)
    eg_white += w_passed
    eg_black += b_passed

    if color == Color.WHITE:
        return ((mg_white - mg_black) * (256 - phase) + (eg_white - eg_black) * phase) / 256
    else:
        return ((mg_black - mg_white) * (256 - phase) + (eg_black - eg_white) * phase) / 256


def get_piece_value_mg(piece: str) -> int:
    return MG_PIECE_VALUES.get(piece, 0)


def get_piece_value_eg(piece: str) -> int:
    return EG_PIECE_VALUES.get(piece, 0)

