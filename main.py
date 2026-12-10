import game_logic


def main():
    game_logic.play_game()

    #replay?
    while True:
        play_again = input("Do you want to play again? (y, n) ")

        if play_again.lower() in ["y", "yes"]:
            game_logic.play_game()
        elif play_again.lower() in ["n", "no"]:
            print("Until next time.")
            break
        else:
            print("Please enter either 'y' or 'n'")


if __name__ == "__main__":
    main()