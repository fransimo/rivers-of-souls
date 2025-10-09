import random

# 1..93, shuffled once
numbers = list(range(1, 94))
random.shuffle(numbers)

# Fixed width = 2 (since 93 < 100)
for i, n in enumerate(numbers, start=1):
    print(f"{i:02d}_{n:02d}")
