import random

print("Welcome to the FruitQuiz!")
print("(All answers must be lowercase.)")
class Quiz:
    def __init__(self, fruits):
        self.fruits = fruits
    def questions(self):
        while(True):
            fruit = random.choice(list(self.fruits.keys()))
            print(f"What is the color of the {fruit}?")
            b = str(input())
            if (b.lower() == (self.fruits[fruit])):
                print("Correct Answer!")
                break
            else:
                print("Incorrect Answer. You may not try again.")
                break
        

a = Quiz(dict({"apple": "red", "watermelon": "red", "orange": "orange", "banana": "yellow"}))
a.questions()