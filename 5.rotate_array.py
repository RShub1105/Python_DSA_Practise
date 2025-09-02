# rotate array.
def rotate_array(r,a):
    a = a % len(r)
    return r[-a:] + r[:-a]
print(rotate_array([1,2,3,4,5],2))