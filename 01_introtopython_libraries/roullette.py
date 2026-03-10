import random

colors = ["Red", "Black", "Green"]

results = random.choices(colors, weights=[18, 18, 2],k=10)
print(results)