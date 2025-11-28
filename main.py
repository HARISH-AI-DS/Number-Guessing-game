def computer_guess_game():
    print("I want to play a game with you!")
    print("Please THINK of a number between 1 and 10,000.")
    print("Don't tell me... just keep it in your mind.")
    input("Press ENTER once you have your number... ")

    low = 1
    high = 10000
    attempts = 0

    print("\nGreat! Now I will try to guess your number.")
    print("You only need to tell me if I'm (H)igher, (L)ower, or (C)orrect.\n")

    while low <= high:
        attempts += 1
        guess = (low + high) // 2
        print(f"Is your number {guess}?")
        
        feedback = input("Enter H for Higher, L for Lower, or C for Correct: ").lower()

        if feedback == "c":
            print(f"\n🎉 I guessed your number in {attempts} attempts!")
            break
        elif feedback == "h":
            low = guess + 1
        elif feedback == "l":
            high = guess - 1
        else:
            print("Invalid input! Please type H, L, or C.\n")

    print("\nThanks for playing!")

computer_guess_game()
