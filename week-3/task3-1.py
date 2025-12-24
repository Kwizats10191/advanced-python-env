text = input("Enter a string: ")

words = text.split()

for i in range(len(words)):
    words[i] = "".join(sorted(words[i]))

print(" ".join(words))