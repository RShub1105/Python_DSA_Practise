def non_repeat(c):
    for ch in c:
        if c.count(ch) == 1:
            return ch
    return None
print(non_repeat(input("Enter the character without space:")))