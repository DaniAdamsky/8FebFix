sentences = [
    "Hello world",
    "Python is fun",
    "I love coding"
]

split_list = []
for sentence in sentences:
    for word in sentence.split():
        split_list.append(word)

print(split_list)