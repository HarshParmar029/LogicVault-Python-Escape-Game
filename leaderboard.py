# ICT 3SEM PWP | HARSH PARMAR | 92500133012
"""leaderboard.py - save and show the top-5 fastest players (file handling)."""
from datetime import datetime
from pathlib import Path

LEADERBOARD_FILE = Path(__file__).with_name("leaderboard.txt")
TOP_N = 5


def save_score(player):
    """Append  name|escape_time|date  to the leaderboard file."""
    date = datetime.now().strftime("%d-%m-%Y %H:%M")
    name = player.name.replace("|", "/")
    try:
        with open(LEADERBOARD_FILE, "a", encoding="utf-8") as f:
            f.write(f"{name}|{player.escape_time:.1f}|{date}\n")
    except OSError as err:
        print(f"[Error] Could not save score: {err}")


def load_scores():
    """Return list of (name, time, date). Missing file/bad lines are handled."""
    scores = []
    try:
        with open(LEADERBOARD_FILE, "r", encoding="utf-8") as f:
            for line in f:
                parts = line.strip().split("|")
                if len(parts) != 3:
                    continue
                try:
                    scores.append((parts[0], float(parts[1]), parts[2]))
                except ValueError:
                    continue  # skip corrupted line
    except FileNotFoundError:
        pass
    except OSError as err:
        print(f"[Error] Could not read leaderboard: {err}")
    return scores


def show_leaderboard():
    scores = sorted(load_scores(), key=lambda s: s[1])[:TOP_N]
    print("\n===== TOP 5 FASTEST ESCAPES =====")
    if not scores:
        print("No scores yet. Be the first to escape!")
    else:
        print(f"{'Rank':<5}{'Name':<20}{'Time (s)':<10}Date")
        print("-" * 50)
        for rank, (name, t, date) in enumerate(scores, 1):
            print(f"{rank:<5}{name:<20}{t:<10.1f}{date}")
    print()
