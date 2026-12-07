
def chapter4(player):
    print("\n=== CHAPTER 4: THE SECRET ROOM ===")
    print("You notice a hidden door behind a bookshelf.")
    print("Inside the room, you find an old locked box.")

    if player.garden_key:
        print("Your garden key opens the box.")
    else:
        print("The box is unlocked with a small key nearby.")

    print("\nInside the box, you discover a final letter.")
    player.final_letter = True

    print("The letter reveals an important family secret.")
    player.show_inventory()
