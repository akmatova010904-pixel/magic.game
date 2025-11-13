from player.wizard import Wizard
from enemies.monster import Monster
from spells.fireball import cast_fireball
from spells.iceblast import cast_iceblast
from spells.heal import cast_heal
from utils.helpers import wait
from utils.colors import colored

import random

def main():
    print(colored(" Добро пожаловать в игру 'Магия модулей'!", "cyan"))

    wizard = Wizard("Архимаг")
    monster = Monster("Гоблин")

    spells = [cast_fireball, cast_iceblast, cast_heal]

    while wizard.is_alive() and monster.is_alive():
        spell = random.choice(spells)
        spell(wizard, monster)
        wait(1)

    if wizard.is_alive():
        print(colored("Магпобедил!", "green"))
    else:
        print(colored("Монстр оказался сильнее!","red"))

if __name__ == "__main__":
    main()