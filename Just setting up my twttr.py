text = input("Input: ")

for character in text:
    if character.lower() not in "aeiou":
        print(character, end="")

print()
