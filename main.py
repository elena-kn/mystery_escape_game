
def show_intro():
    print("========== ~~~~~ ==========")
    print("--Hello welcome to my game--")
    print("==============================")
    print("     MYSTERY ESCAPE GAME")
    print("==============================")
    print()
    print("You wake up in a locked room.")
    print("You need to find a way to escape.")
    print()

def user_guide():
    print("===== USER GUIDE =======")
    print(" Add a new game")
    print("View all game")
    print("Mark a game as completed")
    print("Delete a game")
    print("Exit")

def play_room():
    has_key = False

    while True:
        print()
        print("What do you want to do?")
        print("1. Check the door")
        print("2. Look under the table")
        print("3. Look at the window")
        print("4. Look at a short gude")

        choice = input("Choose 1, 2, or 4: ")

        if choice == "1":
            if has_key:
                print()
                print("You use the key.")
                print("The door opens!")
                print("You solved the mystery and escaped from the room!")
                return
            else:
                print()
                print("The door is locked.")

        elif choice == "2":
            if has_key:
                print()
                print("There is nothing else under the table.")
            else:
                print()
                print("You found a small key!")
                has_key = True

        elif choice == "3":
            print()
            print("The window is too high to reach.")
        elif choice == "4":
            user_guide()
            print("what's your guide")
            

        else:
            print()
            print("Game over!")
            return


def main():
    show_intro()
    play_room()


main()
