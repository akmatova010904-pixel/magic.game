from utils.colors import colored

def cast_fireball(wizard, monster):
    dmg = 20
    monster.take_damage(dmg)
    print(colored(f" {wizard.name} кидает огненный шар! -{dmg} HP монстру.", "red"))
