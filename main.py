
from chapter1 import chapter1
from chapter2 import chapter2
from chapter3 import chapter3
from chapter4 import chapter4
from chapter5 import chapter5


class Player:
    def __init__(self, name):
        self.name = name
        self.photograph = False
        self.garden_key = False
        self.diary = False
        self.final_letter = False

    def show_inventory(self):
        print("\n--- YOUR INVENTORY ---")
        print("Old photograph:", self.photograph)
        print("Garden key:", self.garden_key)
        print("Diary:", self.diary)
        print("Final letter:", self.final_letter)


def main():
    print("THE MYSTERY OF THE ABANDONED MANSION")
    print("Welcome to Brookville!")

    name = input("Enter your name: ")
    player = Player(name)

    print(f"\nWelcome, {player.name}!")

    chapter1(player)
    chapter2(player)
    chapter3(player)
    chapter4(player)
    chapter5(player)

    print("\nThank you for playing!")


if __name__ == "__main__":
    main()
