# ICT 3SEM PWP | HARSH PARMAR | 92500133012
"""Simple tests: run  python test_logicvault.py"""
import unittest
import rooms
from player import Player


class TestRooms(unittest.TestCase):
    def test_prime(self):
        self.assertEqual(rooms.next_prime(23), 29)
        self.assertTrue(rooms.is_prime(2))
        self.assertFalse(rooms.is_prime(27))

    def test_fibonacci(self):
        for _ in range(200):
            shown, ans = rooms.generate_room2()
            self.assertEqual(ans, shown[-1] + shown[-2])

    def test_triangle_exactly_one_right(self):
        for _ in range(500):
            opts, letter = rooms.generate_room3()
            right = [o for o in opts if rooms.is_right_angled(o)]
            self.assertEqual(len(right), 1)
            self.assertEqual(opts["ABC".index(letter)], right[0])

    def test_clue_lines(self):
        for line in rooms.load_clues():
            threes = [w for w, c in rooms.count_words(line).items() if c == 3]
            self.assertEqual(len(threes), 1)

    def test_player_math(self):
        p = Player("T")
        p.start_timer()
        p.add_penalty()
        p.add_penalty()
        p.finish()
        self.assertEqual(p.penalty_seconds, 20)
        self.assertGreaterEqual(p.escape_time, 20)


if __name__ == "__main__":
    unittest.main()
