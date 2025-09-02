#check the prime number.
def is_prime(p):
    if p < 2:
        return False
    for i in range(2,int(p ** 0.5)):
        if p % i == 0:
            return False
    return True
print(is_prime(int(input("1.Enter the Number to check the Prime Number:"))))
print(is_prime(int(input("2.Enter the Number second time to check :"))))
