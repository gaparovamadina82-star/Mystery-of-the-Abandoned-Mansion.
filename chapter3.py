
def chapter3(player):
    print("\n=== CHAPTER 3: THE HIDDEN STUDY ===")
    print("Inside the mansion, you discover an old study.")
    print("There are strange symbols on the desk.")

    print("\nA note says: What shines at night?")
    answer = input("Enter your answer: ").lower().strip()

    if answer == "moon":
        print("Correct! You solved the puzzle.")
        player.diary = True
        print("You discover an old family diary.")
    else:
        print("That is not correct.")
        print("You find the diary hidden inside a drawer anyway.")
        player.diary = True

    player.show_inventory()
