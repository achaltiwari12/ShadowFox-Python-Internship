total_jumping_jacks = 100
completed = 0

for i in range(10):
    completed += 10
    print(f"\nYou completed {completed} jumping jacks.")

    tired = input("Are you tired? (yes/no): ").lower()

    if tired == "yes" or tired == "y":

        skip = input("Do you want to skip the remaining sets? (yes/no): ").lower()

        if skip == "yes" or skip == "y":
            print(f"\nYou completed a total of {completed} jumping jacks.")
            break

        elif skip == "no" or skip == "n":
            print(f"{total_jumping_jacks - completed} jumping jacks remaining.")

    elif tired == "no" or tired == "n":

        print(f"{total_jumping_jacks - completed} jumping jacks remaining.")

if completed == total_jumping_jacks:
    print("\nCongratulations! You completed the workout.")