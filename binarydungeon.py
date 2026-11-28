import random
import time

def speech(message, tm):
  print(message)
  time.sleep(tm)

def question(question, answer):
  if int(input(question)) == answer:
    return True
  else:
    return False

def level2():
  speech("You walk carefully into the next room of the dungeon.", 2)
  speech("You expected it to be much longer, but you see a pile of gold at the end - the same one you came to find.", 2)
  speech("Guarding the gold is a large red dragon, with slimy scales and fiery breath.", 2)
  speech('"I will give you this gold only if you can solve my final puzzle.", says the dragon.', 2)
  speech('"Convert my passcode number into binary - Eight digits, no more, no less!"', 3)

  randnum = random.randint(128, 255)
  binary = int(format(randnum, '08b'))

  correct = question("What's the binary form of " + str(randnum) + "? ", binary)

  if correct:
    speech('"This puzzle was supposed to be impossible!", roared the dragon.', 2)
    speech("As a being of my word, this gold is yours.", 2)
    speech("The dragon steps outside, leaving you with freedom and enough gold to last a lifetime.", 2)
    print("———END—OF—STORY———")
    print("———YOU—WIN———")
  else:
    speech("You were wrong! The correct answer was " + str(binary) + "!", 2)
    speech("As the dragon incinerates you with its fire breath, you begin to imagine what would've happened if you'd actually gotten the right answer.", 2)
    print("———END—OF—STORY———")
    print("———YOU—LOSE———")

speech("You walk into the dilapidated dungeon, preparing to fight off hordes of monsters.", 2)
speech("However, to your surprise, you only see a single armored knight, holding the key to the door ahead.", 2)
speech("With a thud, the door behind you shuts quickly.", 2)
speech('"I have chosen a set of 5 numbers, represented in binary. Convert them all correctly and you may proceed", says the knight.', 2)
speech('"How do I do that?", you blurt out, confused as to how binary works.', 2)
speech("You read it from right to left, increasing in powers of two, and each digit can be either a 0 or 1.", 2)
speech("For example, 101 would be 5 since it's four plus one!", 2)
speech("Are you ready?", 0.5)
speech("", 2.5)

allcorrect = True

alreadydone = []

for i in range(5):
  randnum = random.randint(0, 15)
  while randnum in alreadydone:
    randnum = random.randint(0, 15)
  alreadydone.append(randnum)
  binary = format(randnum, '04b')

  correct = question("What's the numerical form of " + str(binary) + "? ", randnum)

  if correct:
    speech("You got it right!", 2)
  else:
    speech("You got it wrong! The answer was " + str(randnum) + ".", 2)
    allcorrect = False
    break



if allcorrect:
  speech("The knight hands you the key to the door behind him and steps aside.", 2)
  speech("Little did you know, you still have a long way to go...", 2)
  level2()
else:
  speech("The knight looks back at you.", 1)
  speech("You can't see his face, but you can tell he is ashamed.", 2)
  speech("The door behind you opens gradually and you step out, defeated by a simple binary puzzle. Great job!", 1)
  print("———END—OF—STORY———")
  print("———YOU—LOSE———")
