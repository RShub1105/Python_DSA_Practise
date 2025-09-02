def long(w):
    words = w.split()
    return max(words,key=len)
print("The longest words in this line is:",long(input("Enter the line:")))

