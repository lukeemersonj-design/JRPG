import time
import random
import sys
import threading

#Variables
XP_earned = 0
XP = 20
roll = [1, 2, 3, 4, 5, 6]
turn = "You"
enemyattack = "Slosh"
HP = 100
startloop = False
placeloop = False
fightloop = False
Mana = 100
currentenemy = "None"
enemyHP = 0
ogreattack = ["Block", "Bat"]
enemy_blocking = False

#Definitions   
def block():
   typing("Enemy Blocked Damage!")

def cast_spell():
    global enemyHP, Mana, enemy_blocking
    if Mana >= 40:
        if enemy_blocking:
            typing(currentenemy + " tried to block, but your spell broke through!")
            enemy_blocking = False
        else:
            typing("Spell hits the enemy for 40 damage!")
        enemyHP -= 40
        Mana -= 40
    else:
        typing("Not enough mana!")
    if enemyHP < 0:
        enemyHP = 0

def earned():
  global XP_earned
  if currentenemy == "Slime":
    XP_earned = 35
  elif currentenemy == "Ogre":
    XP_earned = 40
  else:
    XP_earned = 0

def attacked():
  global HP
  result = rolling()
  if result == 3:
       typing(currentenemy + " Dealt 30 Damage!⚔")
       HP = HP - 30
  elif result == 2:
       typing(currentenemy + " Dealt 20 Damage⚔")
       HP = HP - 20
  elif result == 1:
       typing(currentenemy + " Dealt 10 Damage!⚔")
       HP = HP - 10
  else:
      typing("Attack missed!𝕏")
  if HP < 0:
      HP = 0

def sequence():
    global turn
    global Mana
    Mana = Mana + 10
    if turn == "Enemy":
        turn = "You"
    elif turn == "You":
        turn = "Enemy"
    return turn

def attack(result):
    global enemyHP
    global enemy_blocking
    if enemy_blocking:
        block() 
        enemy_blocking = False 
        return  
    if result == 3:
        typing("Attack landed, enemy lost 30 HP ")
        enemyHP -= 30
    elif result == 2:
        typing("Attack landed, enemy lost 20 HP")
        enemyHP -= 20
    elif result == 1:
        typing("Attack landed, enemy lost 10 HP")
        enemyHP -= 10
    else:
        typing("Attack missed!")
    if enemyHP < 0:
        enemyHP = 0

def slime():
  global enemyHP, currentenemy
  enemyHP = 50
  currentenemy = "Slime"

def ogre():
  global enemyHP, currentenemy
  enemyHP = 100
  currentenemy = "Ogre"

def rolling():
    return random.choice(roll)

def typing(text, delay=0.06):
    for char in text:
      sys.stdout.write(char)
      sys.stdout.flush()
      time.sleep(delay)
    print()


def spinner(cycles=20, delay=0.07, width=20):
    for i in range(1, cycles + 1):
        filled_length = int(width * i / cycles)
        bar = "▰" * filled_length + "▱" * (width - filled_length)
        sys.stdout.write(f"\033[1m[{bar}]\033[0m\r")
        sys.stdout.flush()
        time.sleep(delay)
    sys.stdout.write(" " * (width + 2) + "\r")
    sys.stdout.flush()

def set_attack():
    global enemyattack, enemy_blocking
    if currentenemy == "Ogre":
        enemyattack = random.choice(["Block", "Bat"])
        enemy_blocking = True if enemyattack == "Block" else False
    elif currentenemy == "Slime":
        enemyattack = "Slosh"
        enemy_blocking = False

def hp_loss(damage=None):
    global HP
    if damage is None:
        damage = random.choice([10, 20, 30])
    HP = HP - damage
    if HP < 0:
        HP = 0
    return damage

#code juices
spinner(10, 0.07)
typing("Hello, Welcome to my Action-Based RPG!")
startloop = True

while startloop:
    spinner(10, 0.07)
    typing("Please choose a class.")
    player_class = input("Type: Mage, Rouge or Swordsman > ")
    
    if player_class.lower() == "mage":
        typing("You chose Mage!")
        startloop = False
    elif player_class.lower() == "rogue":
        typing("You chose Rouge!")
        startloop = False
    elif player_class.lower() == "swordsman":
        typing("You chose Swordsman!")
        startloop = False
    else:
        typing("Sorry, Try again...")
spinner(10, 0.07)
placeloop = True
typing(" XP: " + str(XP) + " +20")

while placeloop:
    typing("Where will you go, the castle, the forest, or the town?")
    place = input("> ")
    if place.lower() in ["town","castle","forest"]:
        placeloop = False
    else:
        typing("Sorry, I did not get that.")

#paths
if place.lower() == "castle":
    fightloop = True
    slime()
elif place.lower() == "town":
    fightloop = True
    slime()
elif place.lower() == "forest":
    fightloop = True
    slime()

#fight loop
def start_fight():
   global fightloop
   global turn
   global XP
   typing("There is a " + currentenemy + " in the area! What do you do?")
   while fightloop:

    if enemyHP <= 0:
        earned()
        typing("You won!")
        print("⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⡟⡟⣻⣿⣿⣿⣿⣿⣿⡿⣿⣿⣿⣿⣿⣿⣿⣿")
        print("⣿⣿⣿⣿⡏⡇⣿⣿⣿⣿⢫⢪⢊⣎⣪⣿⣿⢿⢿⣿⣿⡽⣺⣿⣟⢯⢯⣻⣿⣿")
        print("⣿⣿⢿⣿⣷⣧⣿⣿⣿⢣⠣⣿⡿⠿⠿⢿⣿⡯⣎⣿⣿⣿⣿⣿⣿⡽⣕⣗⣿⣿")
        print("⣿⣽⣕⣕⣿⣿⣿⣿⣿⡜⡜⡕⡕⣭⣝⢬⢹⣿⣿⣻⡻⡻⡿⣿⣿⣟⢮⢮⣿⣿")
        print("⣿⣿⣿⣿⣿⣟⣟⡿⣿⣿⡜⡌⡎⡟⢝⢌⣾⣿⡺⣜⣮⣯⡯⣺⢝⡮⡯⣳⣿⣿")
        print("⣿⣿⣿⣿⣿⣾⣾⣽⣿⡿⡇⡎⡼⣾⣾⣿⣿⣿⣝⡞⣞⣿⡿⡳⣿⣾⣿⣿⣿⣿")
        print("⣿⣿⣿⣿⣿⣿⣿⣟⡕⠍⢍⢪⠪⡑⠯⣟⣟⢯⡳⣝⣮⣿⣿⣵⣿⣿⣿⡿⣿⣿")
        print("⣿⣿⣿⣿⣿⣿⣗⢷⠡⢑⢡⠣⠣⠨⣺⣪⢺⢵⣿⣷⣿⢟⢿⣿⡟⡝⡔⡕⣽⣿")
        print("⣿⣿⣿⣿⣿⢯⣺⡽⡎⠌⡊⡪⢘⠸⠵⠡⡂⡫⣿⣿⣷⣜⣼⡿⡸⡸⣸⣾⣾⣿")
        print("⣿⣿⣿⣿⣟⣗⡵⣟⡿⣌⢂⠢⡑⡌⡎⡬⡢⡣⡣⡫⡻⣿⣿⢧⢣⢣⣿⣿⣿⣿")
        print("⣿⣿⣿⡿⣕⣿⣺⢽⢽⢽⢵⢬⣐⠡⢃⠣⡡⣳⣷⣧⡣⡣⡪⡪⡪⣺⣿⣿⣿⣿")
        print("⣿⣿⣿⣻⢮⢷⣻⣪⡳⡽⡽⣽⣺⢽⣫⢯⣻⣾⣿⣿⣿⡿⣾⣾⣿⣿⡪⣎⢿⣿")
        print("⣿⣿⣟⣞⡯⣗⣕⢗⣟⣞⢾⣜⣮⣿⣾⣿⣿⣿⣿⣿⣯⢪⠺⣿⣿⣿⡿⣿⣿⣿")
        print("⣿⣿⣺⢮⡫⣗⣗⣷⣷⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣷⣿⣿⣿⣽⡪⣿⣿")
        print("⣿⣷⣽⣷⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿")
        typing("You earned " + str(XP_earned) + " XP!")
        XP = XP + XP_earned
        print("XP: " + str(XP))
        print("Class: " + player_class.lower())
        fightloop = False
        return

    if HP <= 0:
        typing("𝔾𝔸𝕄𝔼 𝕆𝕍𝔼ℝ")
        print("⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⢿⣿⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿")
        print("⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡿⣟⣿⡽⣷⢿⡾⣟⣯⣿⡷⣟⣾⣽⡾⣟⣿⢿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿")
        print("⣿⣿⣿⣿⣿⣿⣿⣿⣟⣯⡷⣟⣯⣷⡿⣿⢿⣿⣿⣿⡿⣿⣿⣻⣷⢿⣯⢿⣽⢾⡯⣿⣿⣿⣿⣿⣿⣿⣿⣿")
        print("⣿⣿⣿⣿⣿⣿⣟⣗⣟⣾⡽⣿⣽⣷⣿⣿⣿⣿⣽⣷⣿⣿⣿⣻⣽⣿⣻⣯⣿⢽⡯⣷⢯⡿⣿⣿⣿⣿⣿⣿")
        print("⣿⣿⣿⣿⣿⢗⣯⣞⡷⣯⣿⣻⣾⣷⣿⣷⣿⣯⣿⣿⢿⣯⣿⣿⣻⣯⣿⡷⣟⣿⡽⣯⣻⢞⣟⣿⣿⣿⣿⣿")
        print("⣿⣿⣿⣿⢯⣻⣺⣺⡽⣷⣟⣯⣿⣾⣿⣾⣿⣿⣟⣿⣿⣿⣿⣿⣿⣿⣟⣿⡿⣯⣿⣳⢯⣟⢾⢽⣿⣿⣿⣿")
        print("⣿⣿⣿⣿⢽⣺⢵⡯⣟⣯⣿⡿⣿⣿⣿⣿⣿⡿⣿⣿⣿⣿⡿⣿⣿⢿⣿⢿⣿⣻⣷⣻⣽⣺⢽⣝⣿⣿⣿⣿")
        print("⣿⣿⣿⣿⡳⡽⣽⢽⢯⣟⢷⠻⠫⠓⠙⠪⠳⡻⡯⣷⣻⢞⡟⠝⠚⠙⠙⠏⠿⡽⣞⣷⣳⢯⣳⡳⣿⣿⣿⣿")
        print("⣿⣿⣿⣿⣞⢽⣳⣫⢳⠁⠁⠀⠀⠀⠀⠀⠀⠈⡽⣺⡺⡕⠀⠀⠀⠀⠀⠀⠀⠈⠪⡺⡺⣽⡺⣺⣿⣿⣿⣿")
        print("⣿⣿⣿⣿⣯⣻⡪⣞⡌⠀⡀⢀⠀⡀⢀⠀⠀⠀⣯⣗⣯⢇⠀⠀⡀⠄⠠⠀⠠⠀⠀⣝⣝⢮⢯⣿⣿⣿⣿⣿")
        print("⣿⣿⣿⣿⣿⣷⢽⣺⣕⠡⢐⠠⢂⢐⠠⢀⠁⣨⡾⣾⣽⣳⡀⠄⠄⠂⡂⠅⠌⠄⢅⣗⡷⣝⣿⣿⣿⣿⣿⣿")
        print("⣿⣿⣿⣿⣿⣿⣳⣳⣻⡬⡂⠌⡐⡀⡂⣄⣶⡯⣿⣻⣾⣗⣷⣦⡠⠡⠠⠡⠡⢡⡷⣯⣟⢾⣿⣿⣿⣿⣿⣿")
        print("⣿⣿⣿⣿⣿⣿⣗⢵⣳⣻⢽⣞⡶⣾⣻⣽⡷⡿⠋⠁⠁⠻⣷⣻⣽⢿⢾⣺⢾⣻⣻⣗⢯⣿⣿⣿⣿⣿⣿⣿")
        print("⣿⣿⣿⣿⣿⣿⣿⣧⣇⡗⡝⢎⢯⡳⡯⡷⣟⣧⣢⢬⣔⡤⣗⣿⣺⣻⢽⢝⢝⢕⣇⣷⣽⣿⣿⣿⣿⣿⣿⣿")
        print("⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⢕⢝⣞⢽⢽⣺⣞⣿⣺⡽⣗⣗⣗⢗⣕⢳⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿")
        print("⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣗⣕⢵⢹⢝⢞⢞⢮⡳⣫⢗⢗⢕⢇⢧⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿")
        print("⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡼⣗⡿⣟⣾⣿⣮⣾⣷⣽⣿⣳⣻⣵⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿")
        print("⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡯⣳⣻⣿⣺⣟⣷⣽⣿⣺⣽⡾⣕⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿")
        print("⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⡮⣪⢯⡺⣻⢳⡫⣟⢮⣫⡺⣼⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿")
        print("⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣷⣷⣝⣮⣯⣺⣕⣯⣾⣾⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿⣿")
        fightloop = False
        return

    print("Enemy: " + currentenemy + " HP:" + str(enemyHP))
    print("Your HP: " + str(HP))
    if player_class.lower() == "mage":
        print("Mana: " + str(Mana))

    if turn == "You":
        action = input("A: Fight B: Run C: Spell: ").lower()

        if action == "a" or action == "fight":
            if player_class.lower() == "mage":
                typing("You are not a fighter!")
            else:
                result = rolling()
                typing("You rolled a " + str(result))
                attack(result)

        elif action == "b" or action == "run":
            result = rolling()
            if result <= 3:
                typing("You ran away!")
                fightloop = False
                return
            else:
                damage = hp_loss()
                typing("You took " + str(damage) + " damage!")

        elif action == "c" or action == "spell":
            if player_class.lower() == "mage":
                cast_spell()
            else:
                typing("You are not a mage!")

        sequence()

    else:
        set_attack()
        typing("Enemy used " + enemyattack)
        if enemyattack == "Block":
            block()
        else:
            attacked()
        sequence()

start_fight()
#-- Second Fight Dialouge -- #
placeloop = True
typing(" XP: " + str(XP) + " +20")
while placeloop:
    typing("Good job! Now where to? The castle, the forest, or the town?")
    place = input("> ")
    if place.lower() in ["town","castle","forest"]:
        placeloop = False
    else:
        typing("Sorry, I did not get that.")

#paths
if place.lower() == "castle":
    fightloop = True
    ogre()
elif place.lower() == "town":
    fightloop = True
    ogre()
elif place.lower() == "forest":
    fightloop = True
    ogre()
turn = "You"
start_fight()