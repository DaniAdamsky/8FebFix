list1 = ["HELLO", "World", "PYTHON", "code"]
reversed_caps = []
for word in list1:
    if word.isupper():
        word = word[::-1]
        reversed_caps.append(word)
    else:
        reversed_caps.append(word)
print(reversed_caps)