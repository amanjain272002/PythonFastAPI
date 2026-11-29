class Enemy:

    def __init__(self,type_of_enemy,health_points,attack_damage):
        self.__type_of_enemy=type_of_enemy
        self.__health_points=health_points
        self.__attack_damage=attack_damage

    def talk(self):
        print(f'I am a {self.__type_of_enemy}. Be prepared')

    def walk_forward(self):
        print(f'{self.__type_of_enemy} moves closer to you.')
    
    def attack(self):
        print(f'{self.__type_of_enemy} attacks for {self.__attack_damage} damage')

    def get_type_of_enemy(self):
        return self.__type_of_enemy
