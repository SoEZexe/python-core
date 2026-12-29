text = input("Enter a word: ")
count = {}
for word in text:
    if word == " ":
        continue
    count[word] = count.get(word,0) + 1 
for word,c in count.items():
    print(word, "=", c)
