dict1 = {'a': 1, 'b': 2}
dict2 = {'c': 3, 'd': 4}

def merge():
    result = {**dict1, **dict2}
    print(result)

merge()
