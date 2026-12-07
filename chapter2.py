
def chapter2(player):
    print("\n=== CHAPTER 2: THE LOCKED ENTRANCE ===")
    print("You arrive at the abandoned mansion.")
    print("The garden is overgrown with plants.")
    print("You notice a broken statue near the entrance.")

    print("\nSomething shiny is hidden under the statue.")
    choice = input("Do you look under the statue? (yes/no): ").lower()

    if choice == "yes":
        player.garden_key = True
        print("You found a small rusty key!")
    else:
        print("You decide to continue without checking.")

    if player.garden_key:
        print("You use the key to open the mansion door.")
    else:
        print("The door is already slightly open.")
        print("You carefully enter the mansion.")

    player.show_inventory()
