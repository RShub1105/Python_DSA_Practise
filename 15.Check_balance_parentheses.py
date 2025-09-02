def is_balance(s):
    stack = []
    mapping = {')':'(',']':'[','}':'{'}
    for char in s:
        if char in mapping.values():
            stack.append(char)
        elif char in mapping.keys():
            if not stack or stack.pop()!= mapping[char]:
                return False
    return not stack
print("If Balanced Show:",is_balance("{[()]}"))
print("If Unbalanced Show:",is_balance("[{(})]}"))
