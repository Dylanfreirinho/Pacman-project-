import unittest

from game_screen.entities.player import Player


class TestPlayerInitialization(unittest.TestCase):
    def test_player_initialization_sets_basic_attributes(self):
        player = Player(
            player_id="p1",
            color=(255, 255, 0),
            start_position=(5, 7)
        )

        self.assertEqual(player.player_id, "p1")
        self.assertEqual(player.color, (255, 255, 0))
        self.assertEqual(player.position, (5, 7))
        self.assertEqual(player.lives, 3)          # default lives
        self.assertEqual(player.score, 0)          # start zonder score
        self.assertEqual(player.direction, "STOP") # standaard richting


class TestPlayerMovement(unittest.TestCase):
    def test_set_direction_updates_direction(self):
        player = Player("p1", (255, 255, 0), (0, 0))

        player.set_direction("LEFT")

        self.assertEqual(player.direction, "LEFT")

    def test_move_right_updates_position(self):
        player = Player("p1", (255, 255, 0), (5, 5))
        player.set_direction("RIGHT")

        player.move(speed=1)

        self.assertEqual(player.position, (6, 5))

    def test_move_up_updates_position(self):
        player = Player("p1", (255, 255, 0), (5, 5))
        player.set_direction("UP")

        player.move(speed=2)

        # UP = y - speed
        self.assertEqual(player.position, (5, 3))


class TestPlayerLivesAndScore(unittest.TestCase):
    def test_add_score_increases_score(self):
        player = Player("p1", (255, 255, 0), (0, 0))

        player.add_score(10)
        player.add_score(5)

        self.assertEqual(player.score, 15)

    def test_lose_life_decreases_lives_until_zero(self):
        player = Player("p1", (255, 255, 0), (0, 0), lives=2)

        player.lose_life()
        self.assertEqual(player.lives, 1)

        player.lose_life()
        self.assertEqual(player.lives, 0)

    def test_lose_life_does_not_go_below_zero(self):
        player = Player("p1", (255, 255, 0), (0, 0), lives=0)

        player.lose_life()

        self.assertEqual(player.lives, 0)


if __name__ == "__main__":
    unittest.main()
