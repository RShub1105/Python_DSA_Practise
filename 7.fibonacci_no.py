def fibonacci_no(f):
    a,b = 0,1
    result = []
    for _ in range(f):
        result.append(a)
        a,b = b,a+b
    return result
print(fibonacci_no(int(input("Enter the Number you want to check the Fibonaccis : "))))
