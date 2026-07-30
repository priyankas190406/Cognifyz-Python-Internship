from collections import Counter

with open("sample.txt", "r") as file:
    text = file.read().lower()

words = text.split()

count = Counter(words)

print("Word Count:\n")

for word in sorted(count):
    print(f"{word} : {count[word]}")