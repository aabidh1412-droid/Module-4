data = {'banana': 3, 'apple': 5, 'cherry': 2, 'date': 4}

sort_by_keys = dict(sorted(data.items()))
sort_by_values = dict(sorted(data.items(), key=lambda item: item[1]))

print("Original dictionary:", data)
print("Sorted by keys:", sort_by_keys)
print("Sorted by values:", sort_by_values)
