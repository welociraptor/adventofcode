from collections import Counter
import math

# coding python by hand like a boss
with open("input.txt", "r") as f:
    counter = Counter(int(word) for word in f)
    print(math.prod([c for c, _ in counter.most_common(3)]))
    print(math.prod([c for c, _ in counter.most_common()[:-4:-1]]))

