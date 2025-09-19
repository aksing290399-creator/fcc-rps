from RPS import player
from RPS_game import play, quincy, basil, reverend, crepe

# Play 1000 games against each opponent
play(player, quincy, 1000, verbose=False)
play(player, basil, 1000, verbose=False)
play(player, reverend, 1000, verbose=False)
play(player, crepe, 1000, verbose=False)