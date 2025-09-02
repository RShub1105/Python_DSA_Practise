def anagram(s1,s2):
    return sorted(s1) == sorted(s2)# we are checking the anagram is equal or not 
print("To check the Anagram word simply put word like this (word1 give [listen] word2 give[silent] then it give True if not match give False")
word1 = input(f"Enter the first Anagram word :[").lower()
word2 = input(f"Enter the second Anagram word :[").lower()
print(f"You entered: [{word1}] and [{word2}]")# we are checking the words 
print("Result:",anagram(word1,word2))#give the answer in bool
