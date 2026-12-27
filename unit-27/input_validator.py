def get_valid_score():
    """Keep asking until a valid score is entered."""
    while True:
        try:
            score = int(input("Enter your score: "))
            if score < 0 or score > 100:
                raise ValueError("Score must be between 0 and 100.")
            return score
        except ValueError as e:
            if str(e) == "Invalid literal for int() with base 10: ' ' " or "Invalid literal" in str(e):
                print("Please enter a valid whole number.")
            else:
                print(f"Invalid score: {e}")

score = get_valid_score()
print(f"Score recorded: {score}")


