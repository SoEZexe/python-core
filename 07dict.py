text = "python is fun and python is easy and python is fast"
words = text.lower().split()
counts = {}
for word in words:
    counts[word] = counts.get(word,0)+1
print(counts)
from collections import Counter
top_2 = Counter(counts).most_common(2)
print("top 2 words:" ,top_2)
