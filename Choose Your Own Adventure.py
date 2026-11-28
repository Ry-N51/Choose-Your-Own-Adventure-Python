class Question:
    def __init__(self, question, answer1, answer2, dialogue1, dialogue2):
        self.question = question
        self.answer1 = answer1.lower()
        self.answer2 = answer2.lower()
        self.dialogue1 = dialogue1
        self.dialogue2 = dialogue2

    def ask(self):
        while True:
            response = input(self.question).lower().strip()

            if response == self.answer1:
                print(self.dialogue1)
                break
            elif response == self.answer2:
                print(self.dialogue2)
                break
            else:
                print("Please enter " + self.answer1 + " or " + self.answer2 + ".")


print("WELCOME TO THE ADVENTURE!")
print("Your decisions determine your fate.\n")

# Beginning
start = Question(
    "Do you go to the forest or the beach?: ",
    "forest",
    "beach",
    "You enter a dark forest...",
    "You arrive at a beautiful beach..."
)

start.ask()

if start.response if False else True:
    pass

# Forest path
forest = Question(
    "You see a bear nearby. Do you run or climb a tree?: ",
    "run",
    "climb",
    "You run away and stumble into a river!",
    "You climb a tree and spot a cabin in the distance!"
)

forest.ask()

# Beach path
beach = Question(
    "You see a boat and a cave. Do you go to the boat or cave?: ",
    "boat",
    "cave",
    "You get on the boat and sail toward an island!",
    "You enter the cave and discover a hidden treasure chest!"
)

beach.ask()

# Additional adventure
print("\nYour adventure continues...\n")

explore = Question(
    "Do you investigate a mysterious sound or ignore it?: ",
    "investigate",
    "ignore",
    "You find a friendly traveler who offers to help you!",
    "You keep walking and find an abandoned campsite!"
)

explore.ask()

# Traveler path
traveler = Question(
    "The traveler offers you a map or food. Do you take the map or food?: ",
    "map",
    "food",
    "The map reveals a secret passage!",
    "The food gives you energy to continue your journey!"
)

traveler.ask()

# Campsite path
camp = Question(
    "At the campsite, do you rest or keep moving?: ",
    "rest",
    "move",
    "You rest and feel ready for the next challenge!",
    "You walk into a clearing with an old castle!"
)

camp.ask()

# Final challenge
final = Question(
    "You reach a mysterious door. Do you open it or walk away?: ",
    "open",
    "leave",
    "You open the door and discover a legendary treasure! YOU WIN!",
    "You walk away and live to adventure another day!"
)

final.ask()

print("\nTHE END")
input("Press Enter to exit.")