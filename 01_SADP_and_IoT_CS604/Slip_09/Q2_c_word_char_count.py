# Q.2 (c) Word and character count of a given string
text = input("Enter a string: ")

words = text.split()
print("Word count     :", len(words))
print("Character count:", len(text))
print("Characters (no spaces):", len(text.replace(" ", "")))
