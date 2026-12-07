
def chapter1(player):
    print("\n=== CHAPTER 1: THE MYSTERIOUS LETTER ===")
    print("You arrive in the quiet town of Brookville.")
    print("An anonymous letter tells you about a family")
    print("that disappeared many years ago.")

    print("\nYou visit a local shop.")
    print("The shop owner tells you about the abandoned mansion.")

    print("\nYou find an old photograph near the shop.")
    choice = input("Do you take the photograph? (yes/no): ").lower()

    if choice == "yes":
        player.photograph = True
        print("You put the photograph in your bag.")
    else:
        print("You leave the photograph behind.")

    print("A strange symbol is visible in the photograph.")
    player.show_inventory()
