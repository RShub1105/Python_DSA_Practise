def second_largest_no(nums):
    nums = list(set(nums))
    nums.sort()
    return nums[-2]
print(second_largest_no(input("Enter the Number:")))