def unique_word(u):
    words = u.lower().split()
    return set(words)
print(unique_word(input("Enter the word here:")))