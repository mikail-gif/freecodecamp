from rps import player
from rps_game import play, random_player


if __name__ == "__main__":
    results = play(player, random_player, num_games=100)
    print(results)
