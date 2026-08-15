import random

roll_6 = 0
roll_1 = 0
two_sixes = 0
previous_roll = 0

for i in range(20):
    dice = random.randint(1, 6)
    print(f"Roll {i+1}: {dice}")

    if dice == 6:
        roll_6 += 1

    if dice == 1:
        roll_1 += 1

    if previous_roll == 6 and dice == 6:
        two_sixes += 1

    previous_roll = dice

print("\nStatistics")
print("Number of times 6 rolled:", roll_6)
print("Number of times 1 rolled:", roll_1)
print("Number of times two 6s appeared consecutively:", two_sixes)