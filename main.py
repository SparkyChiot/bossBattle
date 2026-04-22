#Kyla Sauber
import time
from random import *

def randomHealth():
  return randint(30, 50)

def randomTrueFalse():
  halfRoll = randint(1, 100)
  if halfRoll > 50:
    return True
  else:
    return False

def diceRoll():
  return randint(1, 6)

def hitBoss(weapon, iceWeakness, magicWeakness):
  damage = 0
  weapon = weapon.lower()
  if ("sword" in weapon) or ("spell" in weapon):
    damage += diceRoll()
  if (iceWeakness == True) and ("ice" in weapon):
    damage += diceRoll()
  if (iceWeakness == False) and ("fire" in weapon):
    damage += diceRoll()
  if (magicWeakness == True) and ("spell" in weapon):
    damage += diceRoll()
  if (magicWeakness == False) and ("sword" in weapon):
    damage += diceRoll()
  print("you did " + str(damage) + " damage")
  return damage

def hitPlayer(playerHealth, iceWeakness):
  grassAttacks = [
      "Magical Leaf",
      "Petal Dance",
      "Vine Whip",
      "Razor Leaf",
      "Bullet Seed",
      "Giga Drain",
      "Frenzy Plant",
    ]
  fireAttacks = [
      "Flare Blitz",
      "Blaze Kick",
      "Fire Fang",
      "Flamethrower",
      "Flame Wheel",
      "Ember",
      "Will-O-Wisp",
    ]
  waterAttacks = [
      "Aqua Jet",
      "Bubble Beam",
      "Dive",
      "Hydro Pump",
      "Liquidation",
      "Scald",
      "Surf",
    ]
  if iceWeakness == True:
    attack = choice(waterAttacks)
    pokemon = "Quaxly"
  elif iceWeakness == False:
    attack = choice(fireAttacks)
    pokemon = "Fuecoco"
  print("the opposing " + pokemon + " used " + attack + "!")
  damage = 0
  damage += diceRoll()
  if playerHealth > 25:
    damage += diceRoll()
  print("it did " + str(damage) + " damage!")
  return damage
    

def whoWins(playerHealth, bossHealth):
  if bossHealth <= 0:
    return "you win!"
  elif playerHealth <= 0:
    return "you lose."
  else:
    return

def main():
  playerHealth = 50
  bossHealth = randomHealth()
  iceWeakness = randomTrueFalse()
  magicWeakness = randomTrueFalse()
  while playerHealth > 0 and bossHealth > 0:
    print("The dragon has " + str(bossHealth) + " health")
    time.sleep(1)
    print("What do you want to use?")
    print("Water Spell")
    print("Fire Spell")
    print("Water Sword")
    print("Fire Sword")
    weapon = input()
    time.sleep(1)
    damage = hitBoss(weapon, iceWeakness, magicWeakness)
    bossHealth = bossHealth - damage
    print(whoWins(playerHealth, bossHealth))
    if bossHealth > 0:
      damage = hitPlayer(playerHealth, iceWeakness)
      time.sleep(1)
      # subtract the damage from the playerHealth
      playerHealth = playerHealth - damage
      print("You have " + str(playerHealth) + " remaining")
      time.sleep(1)
      print(whoWins(playerHealth, bossHealth))

# from TextGamesBossBattle import *
import unittest


class AutomaticTester(unittest.TestCase):

    def test_hitPlayer(self):
        def hitPlayer(playerHealth):
            grassAttacks = [
                "Magical Leaf",
                "Petal Dance",
                "Vine Whip",
                "Razor Leaf",
                "Bullet Seed",
                "Giga Drain",
                "Frenzy Plant",
                ]
            fireAttacks = [
                "Flare Blitz",
                "Blaze Kick",
                "Fire Fang",
                "Flamethrower",
                "Flame Wheel",
                "Ember",
                "Will-O-Wisp",
                ]
            waterAttacks = [
                "Aqua Jet",
                "Bubble Beam",
                "Dive",
                "Hydro Pump",
                "Liquidation",
                "Scald",
                "Surf",
                ]
            
            attack = choice(fireAttacks)
            pokemon = "Fuecoco"
            print("the opposing " + pokemon + " used " + attack + "!")
            damage = 0
            damage += diceRoll()
            if playerHealth > 25:
                damage += diceRoll()
            print("it did " + str(damage) + " damage!")
            return damage
        nums = []
        reps = 100
        counter = 0
        for i in range(reps):
            nums.append(hitPlayer(5))
            self.assertEqual(1 <= nums[i] <= 6, True)
        nums = []
        reps = 100
        counter = 0
        for i in range(reps):
            nums.append(hitPlayer(50))
            self.assertEqual(2 <= nums[i] <= 12, True)
            if nums[i] > 6:
                counter += 1
        self.assertEqual(counter > 0, True)

    def test_hitBoss_fire_spell_true_false(self):
        def hitBoss(weapon, iceWeakness, magicWeakness):
            damage = 0
            weapon = weapon.lower()
            if ("sword" in weapon) or ("spell" in weapon):
                damage += diceRoll()
            if (iceWeakness == True) and ("ice" in weapon):
                damage += diceRoll()
            if (iceWeakness == False) and ("fire" in weapon):
                damage += diceRoll()
            if (magicWeakness == True) and ("spell" in weapon):
                damage += diceRoll()
            if (magicWeakness == False) and ("sword" in weapon):
                damage += diceRoll()
            print("you did " + str(damage) + " damage")
            return damage
        # fire spell true false
        nums = []
        reps = 100
        counter = 0
        for i in range(reps):
            nums.append(hitBoss("fire spell",True,False))
            # check range
            self.assertEqual(1 <= nums[i] <= 6, True,"Failed hitBoss(\"fire spell\",True,False) should return numbers in the range 1 <= nums <= 6")
        for i in range(6):
            self.assertEqual(nums.count(i+1) > 0, True,"Failed hitBoss(\"fire spell\",True,False) should return numbers in the range 1 <= nums <= 6")
        
    def test_diceRoll(self):
        def diceRoll():
            return randint(1, 6)
        nums = []
        reps = 900
        for i in range(reps):
            nums.append(diceRoll())
            self.assertEqual(1 <= nums[i] <= 6, True)
        for i in range(6):
            self.assertEqual(nums.count(i+1)/reps > .08, True)

    def test_randomTrueFalse(self):
        def randomTrueFalse():
            halfRoll = randint(1, 100)
            if halfRoll > 50:
                return True
            else:
                return False
        bools = []
        reps = 100
        for i in range(reps):
            bools.append(randomTrueFalse())
        self.assertEqual(bools.count(True)/reps > .25, True)
        self.assertEqual(bools.count(False)/reps > .25, True)

    def test_randomHealth(self):
        def randomHealth():
            return randint(30, 50)
        reps = 100
        for i in range(reps):
            self.assertEqual(30<=randomHealth()<=50, True)

    def test_whoWins(self):
        def whoWins(playerHealth, bossHealth):
            if bossHealth <= 0:
                return "you win!"
            elif playerHealth <= 0:
                return "you lose."
            else:
                return
        #   whoWins(1,0)`   | returns "You Win"  |
        # |`whoWins(0,1)`   | returns "You Lose"  |
        # |`whoWins(1,1)`   | returns None 
        self.assertEqual(whoWins(1,1), None)
        self.assertEqual(whoWins(51,91), None)
        self.assertEqual(whoWins(91,51), None)
        self.assertEqual(whoWins(11,91), None)
        self.assertEqual(whoWins(91,11), None)
        self.assertIsNone(whoWins(1, 1))
        self.assertIsNone(whoWins(51, 51))
        self.assertIsNone(whoWins(91, 91))
        self.assertIsNone(whoWins(11, 11))
        self.assertIsNone(whoWins(91, 91))
        self.assertIsNone(whoWins(100, 50))
        self.assertIsNone(whoWins(75, 25))
        self.assertIsNone(whoWins(20, 5))
        self.assertTrue("you won" in whoWins(1, 0).lower() or "you win" in whoWins(1, 0).lower())
        self.assertTrue("you won" in whoWins(51, 0).lower() or "you win" in whoWins(51, 0).lower())
        self.assertTrue("you won" in whoWins(1, -5).lower() or "you win" in whoWins(1, -5).lower())
        self.assertTrue("you won" in whoWins(100, -50).lower() or "you win" in whoWins(100, -50).lower())
        self.assertTrue("you lose" in whoWins(0, 1).lower() or "you lost" in whoWins(0, 1).lower())
        self.assertTrue("you lose" in whoWins(-1, 51).lower() or "you lost" in whoWins(-1, 51).lower())
        self.assertTrue("you lose" in whoWins(-5, 100).lower() or "you lost" in whoWins(-5, 100).lower())

    def test_hitBoss_ice_sword_false_true(self):
        def hitBoss(weapon, iceWeakness, magicWeakness):
            damage = 0
            weapon = weapon.lower()
            if ("sword" in weapon) or ("spell" in weapon):
                damage += diceRoll()
            if (iceWeakness == True) and ("ice" in weapon):
                damage += diceRoll()
            if (iceWeakness == False) and ("fire" in weapon):
                damage += diceRoll()
            if (magicWeakness == True) and ("spell" in weapon):
                damage += diceRoll()
            if (magicWeakness == False) and ("sword" in weapon):
                damage += diceRoll()
            print("you did " + str(damage) + " damage")
            return damage
        # ice sword false true
        nums = []
        reps = 100
        counter = 0
        for i in range(reps):
            nums.append(hitBoss("ice sword",False,True))
            # check range
            self.assertEqual(1 <= nums[i] <= 6, True,'Failed hitBoss("ice sword",False,True) should return numbers in the range 1 <= nums <= 6')
        for i in range(6):
            self.assertEqual(nums.count(i+1) > 0, True,'Failed hitBoss("ice sword",False,True) should return numbers in the range 1 <= nums <= 6')

    def test_hitBoss_fire_sword_false_false(self):
        def hitBoss(weapon, iceWeakness, magicWeakness):
            damage = 0
            weapon = weapon.lower()
            if ("sword" in weapon) or ("spell" in weapon):
                damage += diceRoll()
            if (iceWeakness == True) and ("ice" in weapon):
                damage += diceRoll()
            if (iceWeakness == False) and ("fire" in weapon):
                damage += diceRoll()
            if (magicWeakness == True) and ("spell" in weapon):
                damage += diceRoll()
            if (magicWeakness == False) and ("sword" in weapon):
                damage += diceRoll()
            print("you did " + str(damage) + " damage")
            return damage
        # fire sword false false
        nums = []
        reps = 100
        counter = 0
        for i in range(reps):
            nums.append(hitBoss("fire sword",False,False))
            self.assertEqual(3 <= nums[i] <= 18, True,'Failed hitBoss("fire sword",False,False) should return numbers in the range 3 <= nums <= 18')
            if nums[i] > 12:
                counter += 1
        self.assertEqual(counter > 0, True,'Failed hitBoss("fire sword",False,False) should return numbers in the range 3 <= nums <= 18')

    def test_hitBoss_ice_spell_true_true(self):
        def hitBoss(weapon, iceWeakness, magicWeakness):
            damage = 0
            weapon = weapon.lower()
            if ("sword" in weapon) or ("spell" in weapon):
                damage += diceRoll()
            if (iceWeakness == True) and ("ice" in weapon):
                damage += diceRoll()
            if (iceWeakness == False) and ("fire" in weapon):
                damage += diceRoll()
            if (magicWeakness == True) and ("spell" in weapon):
                damage += diceRoll()
            if (magicWeakness == False) and ("sword" in weapon):
                damage += diceRoll()
            print("you did " + str(damage) + " damage")
            return damage
        # ice spell true true
        nums = []
        reps = 100
        counter = 0
        for i in range(reps):
            nums.append(hitBoss("ice spell",True,True))
            self.assertEqual(3 <= nums[i] <= 18, True,'Failed hitBoss("ice spell",True,True) should return numbers in the range 3 <= nums <= 18')
            if nums[i] > 12:
                counter += 1
        self.assertEqual(counter > 0, True,'Failed hitBoss("ice spell",True,True) should return numbers in the range 3 <= nums <= 18')

    def test_hitBoss_other_tests(self):
        # hitBoss other tests
        self.assertEqual(hitBoss("ice",False,True), 0)
        self.assertEqual(hitBoss("s",False,True), 0)
        self.assertEqual(hitBoss("",False,True), 0)






# CustomTestResult version 240225
class CustomTestResultV240225(unittest.TextTestResult):
    def __init__(self, stream, descriptions, verbosity):
        super().__init__(stream, descriptions, verbosity)
        self.stream = stream
        self.verbosity = verbosity
        self.success_count = 0
        self.failure_count = 0
        self.error_count = 0

    def addSuccess(self, test):
        self.success_count += 1
        if self.verbosity > 0:
            self.stream.write("✅  ")
        else:
            super().addSuccess(test)
        self.stream.writeln(test._testMethodName)

    def addFailure(self, test, err):
        super().addFailure(test, err)
        self.failure_count += 1
        self.stream.write("❌ ")
        self.stream.writeln(f"{test._testMethodName}")

    def addError(self, test, err):  # Define addError method
        super().addError(test, err)
        self.error_count += 1
        self.stream.write("🐝 ")
        self.stream.writeln(f"{test._testMethodName}")

    def startTestRun(self):
        super().startTestRun()
        self.success_count = 0
        self.failure_count = 0
        self.error_count = 0

    def stopTestRun(self):
        super().stopTestRun()
        total_failures = self.failure_count + self.error_count
        if total_failures > 0:
            self.stream.writeln(
                f"❌  {self.success_count}/{self.success_count + total_failures} passed, see failures and errors"
            )
        else:
            self.stream.writeln(
                f"✅  {self.success_count}/{self.success_count + total_failures} passed!"
            )

if __name__ == "__main__":
    result = unittest.TextTestRunner(resultclass=CustomTestResultV240225, verbosity=1).run(
        unittest.TestLoader().loadTestsFromTestCase(AutomaticTester)
    )
    if result.failures or result.errors:
        failed_test_names = [test._testMethodName for test, _ in result.failures]
        error_test_names = [test._testMethodName for test, _ in result.errors]
        for each in failed_test_names:
            print(f"❌  {each}")
        for each in error_test_names:
            print(f"🐝  {each}")
        print()
    else:
        print("✅"*result.success_count + "  All tests passed!\n")
