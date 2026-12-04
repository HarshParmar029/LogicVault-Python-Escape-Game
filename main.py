# ICT 3SEM PWP | HARSH PARMAR | 92500133012
"""main.py - LogicVault: menu, game flow and timer."""
import rooms
from player import Player
from leaderboard import save_score, show_leaderboard
from rooms import QuitGame, get_input

ROOM_ORDER = [
    rooms.room1_prime_door,
    rooms.room2_fibonacci_lock,
    rooms.room3_triangle_gate,
    rooms.room4_secret_file,
]


def ask_name():
    """Ask for a non-empty name (max 20 chars)."""
    while True:
        name = get_input("Enter your name:\n>> ")
        if name:
            return name[:20]
        print("Name cannot be empty.")


def play_game():
    try:
        player = Player(ask_name())
        print(f"\nWelcome, {player.name}! Type 'quit' anytime to leave.\n")
        player.start_timer()
        for room in ROOM_ORDER:  # rooms in order, next only after correct answer
            room(player)
        player.finish()
    except QuitGame:
        print("\nYou quit the game. No score saved.\n")
        return
    print("You escaped!")
    print(player.summary() + "\n")
    save_score(player)


def main():
    print("(ICT 3SEM PWP | HARSH PARMAR | 92500133012)")
    while True:
        print("\n===== LOGICVAULT =====")
        print("1. Start game")
        print("2. View leaderboard")
        print("3. Exit")
        try:
            choice = get_input(">> ")
        except QuitGame:
            choice = "3"
        if choice == "1":
            play_game()
        elif choice == "2":
            show_leaderboard()
        elif choice == "3":
            print("Goodbye!")
            break
        else:
            print("Invalid choice. Enter 1, 2 or 3.")


if __name__ == "__main__":
    main()
