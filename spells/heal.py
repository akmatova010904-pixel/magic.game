from utils.colors import colored

def cast_heal(wizard, monster):
    heal_amount = 10
    wizard.heal(heal_amount)
    print(colored(f" {wizard.name} исцеляется на {heal_amount} HP!", "green"))
