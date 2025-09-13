names = ["Ana", "Bruno", "Carlos", "Ana", "Bruno", "Ana"]

dictionary = {}

for name in names:
    dictionary[name] = 0

print(dictionary)

for name in names:
    if name in dictionary:
        dictionary[name]+= 1

print(dictionary, "\n")

listComprehension = [name for name in names if dictionary[name] > 1]
print(listComprehension)
