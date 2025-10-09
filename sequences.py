import random

# Generate a list of numbers from 1 to 93
numbers = list(range(1, 94))

# Shuffle the list randomly
random.shuffle(numbers)

# Now you can get unique numbers one by one:
for n in numbers:
    print(n)
