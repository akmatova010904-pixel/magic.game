class Monster:
    def __init__(self, name, health=60):
        self.name = name
        self.health = health

    def take_damage(self, dmg):
        self.health -= dmg
        if self.health < 0:
            self.health = 0

    def is_alive(self):
        return self.health > 0
