names = []
while True:
    try:
        name = input()
        if name == "":
            break
        names.append(name)
    except EOFError:
        break

alex_pos = -1
levon_pos = -1
i = 0
while i < len(names):
    if names[i] == "Александра":
        alex_pos = i
    elif names[i] == "Левон":
        levon_pos = i
    i += 1

count = 0
i = alex_pos + 1
while i < levon_pos:
    count += 1
    i += 1
print(count)