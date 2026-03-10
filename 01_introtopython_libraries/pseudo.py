import random

# Demonstration 1: Predictable with same seed
print("DEMONSTRATION 1: Same seed = Same numbers")
random.seed(123)  # Set the seed
print("First sequence:")
for _ in range(5):
    print(f"  {random.randint(1, 100)}")

random.seed(123)  # Reset to same seed
print("\nSecond sequence (same seed):")
for _ in range(5):
    print(f"  {random.randint(1, 100)}")  # Exactly the same numbers!

# Demonstration 2: Different seeds = Different sequences
print("\nDEMONSTRATION 2: Different seeds = Different numbers")
random.seed(456)  # Different seed
print("Sequence with seed 456:")
for _ in range(3):
    print(f"  {random.random():.5f}")

# Demonstration 3: The illusion of randomness
print("\nDEMONSTRATION 3: The distribution illusion")
random.seed()  # Uses system time as seed (common default)

# Let's generate many numbers and see their distribution
count_high = 0
count_low = 0
for _ in range(10000):
    num = random.random()  # Returns 0.0 to 1.0
    if num > 0.5:
        count_high += 1
    else:
        count_low += 1

print(f"Numbers above 0.5: {count_high}")
print(f"Numbers below/equal 0.5: {count_low}")
print(f"Ratio: {count_high/count_low:.2f}:1 (should be close to 1:1)")