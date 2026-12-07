import math
import os

class Character:
    attack : int
    defense : int

    def __init__(self, atk : int, defe : int):
        self.attack = atk
        self.defense = defe
        

class Skill:
    power : int

    def __init__(self, pow : int):
        self.power = pow

def damageCalc(user: Character, target : Character, skill : Skill):
    damage : int
    damage = int((skill.power + user.attack/2) - target.defense/3)
    if damage < 1:
        damage += 1
    print(f"{user.attack} Atk -> {target.defense} Def")
    print(f"{skill.power} Pow")
    print(f"MinRoll = {damage*0.95}")
    print(f"Damage  = {damage}")
    print(f"MaxRoll = {damage*1.1}")

os.system('cls' if os.name == 'nt' else 'clear')

AllD = Character(atk=20, defe=5)
AllO = Character(atk=5, defe=20)

Atk = Skill(5)
Atk2 = Skill(10)
damageCalc(AllO, AllD, Atk)
print("---------------------------------|")
damageCalc(AllD, AllO, Atk)
print("---------------------------------|")
damageCalc(AllO, AllO, Atk2)
print("---------------------------------|")
damageCalc(AllD, AllD, Atk2)