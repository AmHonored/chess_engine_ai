"""
Run a match between two player files.
Students should submit their files as player1.py or player2.py
"""
from base_ai import Color
from game_controller_gui import GameControllerGUI
from player1 import Player as Player2
from player import Player as Player1
# from player2 import Player as Player2


def main():
    """Run a match between player1.py and player2.py"""
    
    print("="*60)
    print("CHESS AI MATCH")
    print("="*60)
    print("\nLoading players from player1.py and player2.py...\n")
    
    # Load player1 (White)
    try:
        player1 = Player2(Color.WHITE, max_depth=4)
        print("Loaded Player1 from player1.py (WHITE)")
    except Exception as e:
        print(f"\nERROR: Could not load player1.py")
        print(f"Error: {e}")
        print("Make sure player1.py exists and contains a Player1 class inheriting from BaseAI")
        return
    
    # Load player2 (Black)
    try:
        player2 = Player1(Color.BLACK, max_depth=4)
        print(f"Loaded Player2 from player2.py (BLACK)")
    except Exception as e:
        print(f"\nERROR: Could not load player2.py")
        print(f"Error: {e}")
        print("Make sure player2.py exists and contains a Player2 class inheriting from BaseAI")
        return
    
    print(f"\n{'='*60}")
    print(f"MATCH: Player1 (WHITE) vs Player2 (BLACK)")
    print(f"{'='*60}")
    
    # Create game controller with GUI
    controller = GameControllerGUI(
        white_ai=player1,
        black_ai=player2,
        time_per_move=4.0,
        max_moves=200
    )
    
    controller.run_game()
    
    # Get final result
    is_over, winner, reason = controller.is_game_over()
    if is_over:
        if winner:
            winner_name = "Player1" if winner == Color.WHITE else "Player2"
            print(f"\n{'='*60}")
            print(f"GAME OVER: {winner_name} wins by {reason}!")
            print(f"{'='*60}")
        else:
            print(f"\n{'='*60}")
            print(f"GAME OVER: Draw by {reason}!")
            print(f"{'='*60}")


if __name__ == "__main__":
    main()

