# List of friends' names
friends = ["Rahul", "Priya", "Aman", "Neha", "Rohit"]

# Create list of tuples (name, length)
friends_info = []

for name in friends:
    friends_info.append((name, len(name)))

# Display the result
print("Friends and the length of their names:\n")

for friend in friends_info:
    print(friend)