def is_armstrong(num):
    digit = [int(d)for d in str(num)]
    power = len(digit)
    return num == sum(d**power for d in digit)
print(is_armstrong(int(input("Enter the Number(like,153) to check does it is armstrong number or not = "))))
