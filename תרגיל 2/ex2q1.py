from random_tuples import create_random_tuples

data = create_random_tuples(5, 3, [int, float, str])

print("sorted by int:")
print(sorted(data, key=lambda x: x[0]))

print("\n sorted by float:")
print(sorted(data, key=lambda x: x[1]))

print("\n sorted by str:")
print(sorted(data, key=lambda x: x[2]))
