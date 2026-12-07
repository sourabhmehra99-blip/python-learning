# # 1. Check whether a string is a palindrome.

string = input("Enter a string: ")

# if string == string[::-1]:
#     print("The string is a palindrome.")
# else:
#     print("The string is not a palindrome.")

i = 0
j = len(string) - 1
is_palindrome = True

while i < j:
    if string[i] != string[j]:
        is_palindrome = False
        break
    i += 1
    j -= 1

if is_palindrome:
    print("The string is a palindrome.")
else:
    print("The string is not a palindrome.")

# # 2. Count vowels, consonants, digits,special characters and spaces in a string.

string = input("Enter a string: ")
vowels = 0
consonants = 0
digits = 0
spaces = 0
special_characters = 0

for _ in string:
    if _.isalpha():
        if _ in 'aeiouAEIOU':
            vowels += 1
        else:
            consonants += 1
    elif _.isdigit():
        digits += 1
    elif _.isspace():
        spaces += 1
    elif not _.isalnum():
        special_characters += 1

print("Vowels:", vowels)
print("Consonants:", consonants)    
print("Digits:", digits)
print("Spaces:", spaces)
print("Special characters:", special_characters)