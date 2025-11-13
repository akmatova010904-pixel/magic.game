from utils.colors import colored

def cast_iceblast(wizard, monster):
    dmg = 15
    monster.take_damage(dmg)
    print(colored(f" {wizard.name} применяет ледяной взрыв! -{dmg} HP монстру.", "cyan"))
