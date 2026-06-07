from mpfmc.tests.FullMpfMachineTestCase import FullMachineTestCase

class TestGeneral(FullMachineTestCase):

    def test_simple_game(self):
        # game begins in Attract Mode w/ 4 balls in the trough
        self.assertModeRunning('attract')
        self.assertModeNotRunning('base')
        self.assertEqual(4,
            self.machine.ball_devices["bd_trough"].balls)

        # player starts a game, moving a ball from
        # the trough to the plunger
        self.hit_and_release_switch("s_start")
        self.advance_time_and_run(1)
        self.assertEqual(3,
            self.machine.ball_devices["bd_trough"].balls)
        self.assertEqual(1,
            self.machine.ball_devices["bd_plunger"].balls)
        self.assertEqual(0, self.machine.playfield.balls)
        self.assertModeRunning('base')
        self.assertModeNotRunning("attract")

        # we now have a player object we can examine
        player = self.machine.game.player
        self.assertEqual(1, player.ball)

        # player plunges, hits a switch and makes some points
        self.assertEqual(0, player.score)
        self.hit_and_release_switch("s_shooter")
        self.advance_time_and_run(1)
        self.assertEqual(0,
            self.machine.ball_devices["bd_plunger"].balls)
        self.hit_and_release_switch("s_pop_1")
        self.assertEqual(1, self.machine.playfield.balls)
        self.advance_time_and_run(1)
        self.assertEqual(100, player.score)

        # player drains the ball
        self.hit_switch_and_run("s_trough_1", 3)
        self.assertEqual(0, self.machine.playfield.balls)
        self.assertEqual(2, player.ball)

        # player has a lousy ball 2
        self.assertEqual(3,
            self.machine.ball_devices["bd_trough"].balls)
        self.assertEqual(1,
            self.machine.ball_devices["bd_plunger"].balls)
        self.assertEqual(0, self.machine.playfield.balls)
        self.hit_and_release_switch("s_shooter")
        self.advance_time_and_run(1)
        self.hit_and_release_switch("s_pop_1")
        self.assertEqual(200, player.score)
        self.hit_switch_and_run("s_trough_1", 3)
        self.assertEqual(3, player.ball)

        # player's last ball
        self.assertEqual(3,
            self.machine.ball_devices["bd_trough"].balls)
        self.assertEqual(1,
            self.machine.ball_devices["bd_plunger"].balls)
        self.assertEqual(0, self.machine.playfield.balls)
        self.hit_and_release_switch("s_shooter")
        self.advance_time_and_run(1)
        self.hit_and_release_switch("s_pop_1")
        self.assertEqual(300, player.score)
        self.hit_switch_and_run("s_trough_1", 5)
        self.assertEqual(0, self.machine.playfield.balls)

        # endofgame mode runs before returning to Attract
        self.assertEqual(0, self.machine.ball_devices["bd_plunger"].balls)
        self.assertEqual(0, self.machine.playfield.balls)
        self.assertEqual(4, self.machine.ball_devices["bd_trough"].balls)
        self.advance_time_and_run(1)
        self.assertModeNotRunning("attract")
        self.assertModeRunning("endofgame")

        # after the chime sequence, returns to Attract
        self.advance_time_and_run(2)
        self.assertModeRunning("attract")
