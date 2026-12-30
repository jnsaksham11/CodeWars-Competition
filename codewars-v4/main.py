from engine.main import Game
import scriptblue
import scriptred
import test_script_new
from sample_scripts import sample3
import working

from random import randrange as rand

if __name__ == "__main__":
    dim = rand(40, 65, 2)
    G = Game((dim, dim),test_script_new , test_script_new)
    G.run_game()