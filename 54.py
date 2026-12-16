test_dict = {'a': 1, 'b': 2, 'c': 3, 'd': 2, 'e': 4}

print("Original dictionary:", test_dict)

K = 2

res = 0

for key in test_dict:
    if test_dict[key] == K:
        res += 1

print(f"Number of keys with value {K}: {res}")