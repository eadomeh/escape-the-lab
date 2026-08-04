# ESCAPE THE LAB - a text adventure game
health = 100
inventory = []
current_room = 1
game_over = False

print("==========================")
print("      ESCAPE THE LAB")
print("==========================")
print(f"Health: {health}")
print()
print("Good luck...")

while not game_over:
    # ---------------- ROOM 1 ----------------
    if current_room == 1:
        print("ROOM 1: A locked lab. There's a desk and a shelf.")
        choice = input("Do you check the 'desk', 'shelf', or 'window'? ").lower()
        if choice == "desk":
            print("You find a keycard!")
            inventory.append("keycard")
        elif choice == "shelf":
            print("Just dusty old books. Nothing useful.")
        elif choice == "window":
            print("You just find a flashlight!")
            inventory.append("flashlight")
        else:
            print("That's not a valid choice. You waste some time.")

        if "keycard" in inventory:
            print("You use the keycard and unlock the door. Moving to Room 2!\n")
            current_room = 2
        else:
            print("The door is locked. You need to find a way out first.\n")

    # ---------------- ROOM 2 ----------------
    elif current_room == 2:
        print("ROOM 2: A control panel with a 3-digit security code blocks the exit.")
        print("Inventory:")
        for x in inventory:
            print(f"-{x}")
        secret_code = 427
        attempts = 0
        max_attempts = 3
        solved = False

        while attempts < max_attempts and not solved:
            guess = int(input(f"Enter the code (attempt {attempts + 1}/{max_attempts}): "))
            if guess == secret_code:
                print("Code accepted! The alarm shuts off.")
                solved = True
            elif guess > secret_code:
                print("You're getting there, but go lower! 😜")
            else:
                print("GO HIGHER")
            if not solved:
                health = health - 10
            attempts = attempts + 1
            print(f"Health is now {health}.")
            if health <= 30:
                print("⚠ WARNING")
                print("Critical Health!")
                print("Find a medkit!")

        if solved:
            print("Moving to Room 3!\n")
            current_room = 3
        else:
            print("Too many failed attempts! The lab locks down permanently.")
            game_over = True

        if health <= 0:
            print("Your health hit 0. GAME OVER.")
            game_over = True

    # ---------------- ROOM 3 ----------------
    elif current_room == 3:
        print("ROOM 3: A guard bot blocks the final exit.")
        print(f"Your inventory: {inventory}")
        action = input("Do you 'fight' the bot, 'sneak' past it or 'talk'? ").lower()

        if action == "sneak" and "flashlight" in inventory:
            print("You use the flashlight to blind its sensors and slip past. You escape!")
            game_over = True
            print("\n*** YOU ESCAPED THE LAB! ***")
        elif action == "sneak":
            print("You don't have a flashlight. The bot spots you and attacks!")
            health = health - 30
        elif action == "fight":
            print("You fight the bot. It's tough.")
            health = health - 20
        elif action == "talk":
            print("Your confidence pays off — the bot seems to respect that. You gain 15 health!")
            health = health + 15
        else:
            print("Invalid choice. The bot attacks while you hesitate.")
            health = health - 15

        print(f"Health is now {health}.")
        if health <= 30:
            print("⚠ WARNING")
            print("Critical Health!")
            print("Find a medkit!")
        if health <= 0:
            print("You collapsed. GAME OVER.")
            game_over = True

# ---------------- END ----------------
print("\n=== FINAL STATS ===")
print(f"Health remaining: {health}")
print(f"Items collected: {inventory}")
print(f"Total items: {len(inventory)}")
