from rps import player
from rps_game import play, quincy, kris, mrugesh, abbey


def assert_win_rate(player_fn, opponent_fn, min_rate=0.6, games=1000):
    results = play(player_fn, opponent_fn, num_games=games)
    assert results["win_rate"] >= min_rate


def test_player_vs_quincy():
    assert_win_rate(player, quincy)


def test_player_vs_kris():
    assert_win_rate(player, kris)


def test_player_vs_mrugesh():
    assert_win_rate(player, mrugesh)


def test_player_vs_abbey():
    assert_win_rate(player, abbey)
