from collections import Counter
import math

# coding python by hand like a boss
counter = Counter(int(word) for word in open("input.txt", "r"))
print(math.prod([c for c, _ in counter.most_common(3)]))
print(math.prod([c for c, _ in counter.most_common()[:-4:-1]]))

