
# old way to check the palindrome.
def is_palindrome():
    s = input("Write a word: ")
    if s == s[::-1]:
        print("It is a palindrome")
    else:
        print("It is not a palindrome")


is_palindrome()





# short form to check the palindrome.

def check_palindrom(s):
    return s == s [::-1]
print(check_palindrom(input("Write the NAME to check the palindrom:")))
print(check_palindrom(input("Write Second time to check the palindrom:")))