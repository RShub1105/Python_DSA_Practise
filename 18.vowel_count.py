def vowel_count(v):
    vowels = "aieou"
    return sum(1 for ch in v.lower() if ch in vowels)
print(vowel_count(input("Enter the line:")))