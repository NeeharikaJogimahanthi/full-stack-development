s=input("Enter the String:")
if s == s[::-1]:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")
text = input("Enter a string: ").upper()
l = text.split()
print("Number of words in the string:", len(l))
vowels = 0
for ch in text:
    if ch in 'AEIOU':
        vowels += 1
print("Number of vowels in the string:", vowels)
