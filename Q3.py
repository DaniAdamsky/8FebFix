list1 = ["Hello", "world", "Python", "java", "Code"]
title = []

for item in list1:
    if item.istitle():
        title.append(item)
print(title)