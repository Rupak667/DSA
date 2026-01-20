text = input()
characters = list(text)
characters.sort()

result = ""
for ch in characters:
    result += ch

print(result)
