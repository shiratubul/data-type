from random_tuples import create_random_tuples
from ex1q4 import find_min

a = create_random_tuples(100, 3, [int, float, str])

min_item, max_item = find_min(a, key=lambda x: x[2])

print("min=", min_item)
print("max=", max_item)
