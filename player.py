# ICT 3SEM PWP | HARSH PARMAR | 92500133012
"""player.py - Player class: name, penalties, timer and escape time."""
import time


class Player:
    """Stores one player's game data and calculates the escape time."""

    PENALTY_SECONDS = 10  # each wrong/invalid answer costs 10 s

    def __init__(self, name):
        self.name = name
        self.penalties = 0          # number of wrong/invalid answers
        self.time_taken = 0.0       # real time spent playing (seconds)
        self.escape_time = 0.0      # time_taken + penalty seconds
        self._start = None

    def start_timer(self):
        """Start the stopwatch (called right after the name is entered)."""
        self._start = time.time()

    def add_penalty(self):
        """Add one penalty (10 seconds)."""
        self.penalties += 1

    @property
    def penalty_seconds(self):
        return self.penalties * self.PENALTY_SECONDS

    def finish(self):
        """Stop the stopwatch and calculate the escape time."""
        self.time_taken = time.time() - self._start
        self.escape_time = self.time_taken + self.penalty_seconds
        return self.escape_time

    def summary(self):
        return (f"Time: {self.time_taken:.0f} s  "
                f"Penalty: {self.penalty_seconds} s  "
                f"Escape time: {self.escape_time:.0f} s")
