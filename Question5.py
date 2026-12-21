count = 0
with open("story.txt", "r") as f:
    for line in f:
        if not line.startswith('T'):
            count = count + 1
print(count)
