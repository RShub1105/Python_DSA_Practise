def find_duplicate(fd):
    seen = set()
    duplicates = set()
    for num in fd:
        if num in seen:
            duplicates.add(num)
        else:
            seen.add(num)
    return list(duplicates)
print(find_duplicate(input("Add the number Using space:")))
    