# ICT 3SEM PWP | HARSH PARMAR | 92500133012
"""rooms.py - user-defined module containing the four room functions.

Each room has two parts:
  * generate_roomN()  -> builds a random puzzle (easy to test)
  * roomN_xxx(player) -> shows the puzzle and keeps asking until solved
"""
import random
from pathlib import Path

CLUE_FILE = Path(__file__).with_name("clues.txt")

DEFAULT_CLUES = [
    "key door key lamp door key",
    "moon star moon sun star moon",
    "gold coin gold ring coin gold",
    "fire ice fire wind ice fire",
    "lock code lock safe code lock",
    "rain cloud rain storm cloud rain",
    "book pen book ink pen book",
    "tree leaf tree root leaf tree",
]


class QuitGame(Exception):
    """Raised when the player types 'quit' (no score is saved)."""


# ---------------------------------------------------------------- helpers
def get_input(prompt):
    """Read input; 'quit' (or Ctrl+D / Ctrl+C) stops the game."""
    try:
        text = input(prompt).strip()
    except (EOFError, KeyboardInterrupt):
        raise QuitGame
    if text.lower() == "quit":
        raise QuitGame
    return text


def play_room(player, prompt, parser, is_correct):
    """Ask until the answer is correct. Wrong or invalid = +10 s penalty."""
    while True:
        raw = get_input(prompt)
        try:
            value = parser(raw)
        except ValueError:
            player.add_penalty()
            print("Invalid input. 10-second penalty.")
            continue
        if is_correct(value):
            print("Door opened!\n")
            return
        player.add_penalty()
        print("Wrong. 10-second penalty.")


# ---------------------------------------------------------------- Room 1
def is_prime(n):
    """True if n is prime (loop + conditions)."""
    if n < 2:
        return False
    for i in range(2, int(n ** 0.5) + 1):
        if n % i == 0:
            return False
    return True


def next_prime(n):
    """Smallest prime strictly greater than n."""
    n += 1
    while not is_prime(n):
        n += 1
    return n


def generate_room1():
    start = random.randint(10, 150)
    return start, next_prime(start)


def room1_prime_door(player):
    start, answer = generate_room1()
    print(f"ROOM 1: Enter the next prime number after {start}.")
    play_room(player, ">> ", int, lambda v: v == answer)


# ---------------------------------------------------------------- Room 2
def fib_term(a, b, n):
    """n-th term (0-based) of a Fibonacci-type sequence starting a, b (recursion)."""
    if n == 0:
        return a
    if n == 1:
        return b
    return fib_term(a, b, n - 1) + fib_term(a, b, n - 2)


def generate_room2():
    i = random.randint(0, 8)  # random starting point in the real Fibonacci sequence
    shown = [fib_term(1, 1, i + k) for k in range(6)]
    return shown, fib_term(1, 1, i + 6)


def room2_fibonacci_lock(player):
    shown, answer = generate_room2()
    print("ROOM 2: " + ", ".join(map(str, shown)) + ", ?")
    play_room(player, ">> ", int, lambda v: v == answer)


# ---------------------------------------------------------------- Room 3
RIGHT_BASES = [(3, 4, 5), (5, 12, 13), (8, 15, 17), (7, 24, 25), (20, 21, 29)]


def is_right_angled(sides):
    """True if the sides (tuple) form a right-angled triangle."""
    a, b, c = sorted(sides)
    return a * a + b * b == c * c


def is_triangle(sides):
    a, b, c = sorted(sides)
    return a + b > c


def generate_room3():
    """Return (options list of 3 tuples, correct letter). Exactly one is right-angled."""
    k = random.randint(1, 3)
    right = tuple(k * s for s in random.choice(RIGHT_BASES))
    options = [right]
    while len(options) < 3:
        sides = tuple(sorted(random.randint(2, 30) for _ in range(3)))
        if is_triangle(sides) and not is_right_angled(sides) and sides not in options:
            options.append(sides)
    random.shuffle(options)
    correct = "ABC"[options.index(right)]
    return options, correct


def room3_triangle_gate(player):
    options, correct = generate_room3()
    print("ROOM 3: Which is a right-angled triangle?")
    print("  ".join(f"{'ABC'[i]}. {opt}" for i, opt in enumerate(options)))

    def parse(text):
        text = text.upper()
        if text not in ("A", "B", "C"):
            raise ValueError
        return text

    play_room(player, ">> ", parse, lambda v: v == correct)


# ---------------------------------------------------------------- Room 4
def count_words(line):
    """Dictionary of word -> count."""
    counts = {}
    for word in line.lower().split():
        counts[word] = counts.get(word, 0) + 1
    return counts


def three_time_word(line):
    """Return the word appearing exactly 3 times if there is exactly one, else None."""
    winners = [w for w, c in count_words(line).items() if c == 3]
    return winners[0] if len(winners) == 1 else None


def load_clues():
    """Read valid clue lines from clues.txt. Missing/empty file -> rebuild it."""
    try:
        with open(CLUE_FILE, "r", encoding="utf-8") as f:
            lines = [ln.strip() for ln in f if three_time_word(ln)]
        if lines:
            return lines
        print("[Info] clues.txt had no valid clue. Using default clues.")
    except FileNotFoundError:
        print("[Info] clues.txt not found. Creating a new one.")
    except OSError as err:
        print(f"[Info] Could not read clues.txt ({err}). Using default clues.")
        return list(DEFAULT_CLUES)
    try:
        with open(CLUE_FILE, "w", encoding="utf-8") as f:
            f.write("\n".join(DEFAULT_CLUES) + "\n")
    except OSError:
        pass
    return list(DEFAULT_CLUES)


def generate_room4():
    line = random.choice(load_clues())
    return line, three_time_word(line)


def room4_secret_file(player):
    line, answer = generate_room4()
    print(f"ROOM 4: The file contains: {line}")
    print("Which word appears exactly three times?")

    def parse(text):
        if not text.isalpha():
            raise ValueError
        return text.lower()

    play_room(player, ">> ", parse, lambda v: v == answer)
