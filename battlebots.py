# This is the player input version
import random
print("Welcome to Battle Bots. Please proceed with caution, because this game gets really angry if you mess up.")
print(''' 
           ___
          |_|_|
          |_|_|              _____
          |_|_|     ____    |*_*_*|
 _______   _\__\___/ __ \____|_|_   _______
/ ____  |=|      \  <_+>  /      |=|  ____ /
~|    |\|=|======\______//======|=|/|    |~
 |_   |    \      |      |      /    |    |
  \==-|     \     |  2D  |     /     |----|~~/
  |   |      |    |      |    |      |____/~/
  |   |       \____\____/____/      /    / /
  |   |         {----------}       /____/ /
  |___|        /~~~~~~~~~~~~\     |_/~|_|/
   \_/        |/~~~~~||~~~~~\|     /__|/
   | |         |    ||||    |     (/|| \)
   | |        /     |  |     \       //
   |_|        |     |  |     |
              |_____|  |_____|
              (_____)  (_____)
              |     |  |     |
              |     |  |     |
              |/~~~\|  |/~~~\|
              /|___|\  /|___|/
             <_______><_______>
''')
# roundCount=0


# Name Ask
aiBotName = input("\nType your enemy's name: ")
userBattleBotName = input("Type your name: ")


# Bot 1-AI
class aiBot:
    def __init__(self, name):
        self.name = name
        self.health = 20.0
        self.base_armor = 10.0
        self.base_damage = 10.0
        self.speed = 10.0

    def attack(self, enemy):
        damage_dealt = self.base_damage - (self.base_damage * enemy.base_armor / 20)
        enemy.take_damage(damage_dealt)
        print("Attacking!")

    def take_damage(self, damage_dealt):
        self.health -= damage_dealt
        # print("Target health=" + str(self.health))

    def get_stats(self):
        print("Name: " + str(self.name))
        print("Health: " + str(self.health))
        print("Defence: " + str(self.base_armor))
        print("Attack: " + str(self.base_damage))
        print("Speed: " + str(self.speed))

    def action(self, opponent):
        random_num = random.randint(1, 100)
        if random_num <= 20:
            self.build_armor()
        elif random_num <= 40:
            self.build_attack()
        elif random_num <= 60:
            self.build_speed()
        elif random_num <= 90:
            self.attack(opponent)
        else:
            print(str(self.name) + " glitched out!")

    def build_attack(self):
        self.base_armor -= 1
        self.base_damage += 2
        self.speed -= 1

    def build_armor(self):
        self.base_armor += 2
        self.base_damage -= 1
        self.speed -= 1

    def build_speed(self):
        self.base_armor -= 1
        self.base_damage -= 1
        self.speed += 2

    def is_alive(self):
        if self.health <= 0:
            return False
        else:
            return True


# Bot 2- User Controlled
class userBattleBot:
    def __init__(self, name):
        self.name = name
        self.health = 20.0
        self.base_armor = 10.0
        self.base_damage = 10.0
        self.speed = 10.0

    def attack(self, enemy):
        damage_dealt = self.base_damage - (self.base_damage * enemy.base_armor / 20)
        enemy.take_damage(damage_dealt)
        print("Attacking!")

    def take_damage(self, damage_dealt):
        self.health -= damage_dealt
        # print("Target health=" + str(self.health))

    def get_stats(self):
        print("\nName: " + str(self.name))
        print("Health: " + str(self.health))
        print("Defence: " + str(self.base_armor))
        print("Attack: " + str(self.base_damage))
        print("Speed: " + str(self.speed))

    def action(self, opponent):
        actionAsk = input("Would you like to build armor, build attack, build speed, or attack? (Type the action with one space in between words): ")
        if actionAsk == "build armor":
            self.build_armor()
        elif actionAsk == "build attack":
            self.build_attack()
        elif actionAsk == "build speed":
            self.build_speed()
        elif actionAsk == "attack":
            self.attack(opponent)
        else:
            print("YOU SUCK AT TYPING TYPE PROPERLY!!!!")
            print("IM SO MAD IM GONNA MAKE YOU LOSE BECAUSE WINNERS TYPE PROPERLY")
            print(aiBotName + " is the winner, because SOMEBODY CAN\'T TYPE PROPERLY")
            exit()

    def build_attack(self):
        self.base_armor -= 1
        self.base_damage += 2
        self.speed -= 1

    def build_armor(self):
        self.base_armor += 2
        self.base_damage -= 1
        self.speed -= 1

    def build_speed(self):
        self.base_armor -= 1
        self.base_damage -= 1
        self.speed += 2

    def is_alive(self):
        if self.health <= 0:
            return False
        else:
            return True

# Arena


class Arena:
    def __init__(self, bot1, bot2):
        self.bbot1 = bot1
        self.bbot2 = bot2
        self.roundCount = 0

    def battle(self):
        while self.bbot1.is_alive() and self.bbot2.is_alive():
            self.roundCount += 1
            # begin battle round
            if self.bbot1.speed <= self.bbot2.speed:
                self.bbot1.action(self.bbot2)
                self.bbot2.action(self.bbot1)
                self.bbot1.get_stats()
                self.bbot2.get_stats()
                input("Press enter for next round")
                print("\nStart of Round " + str(self.roundCount))

            else:
                self.bbot2.action(self.bbot1)
                self.bbot1.action(self.bbot2)
                self.bbot1.get_stats()
                self.bbot2.get_stats()
                input("\nPress enter for next round")

        if self.bbot1.is_alive():
            print(self.bbot1.name + " is the winner!")
        else:
            print(self.bbot2.name + " is the winner!")


Bot1 = aiBot(aiBotName)
Bot2 = userBattleBot(userBattleBotName)
Arena = Arena(Bot1, Bot2)
Arena.battle()
