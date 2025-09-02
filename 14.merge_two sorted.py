def merge_sortedlist(a,b):
    i = j = 0 
    mereged = []
    while i < len(a) and j < len(b):
        if a[i] < b[j]:
            mereged.append(a[i]); i += 1
        else:
            mereged.append(b[j]); j += 1
    mereged.extend(a[i:]); mereged.extend(b[j:])
    return mereged
print(merge_sortedlist([1,3,5],[2,4,6]))