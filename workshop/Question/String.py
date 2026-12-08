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

# 3. Reverse each word in a sentence (not the sentence order).

sentence = input("Enter the sentence ").split()

for i in sentence:
    print(i[::-1])


# 4. Check whether two strings are anagrams.

string1 = input("Enter first string: ")
string2 = input("Enter second string: ")

if len(string1) == len(string2):
    string1 = sorted(string1.lower())
    string2 = sorted(string2.lower())
    if string1 == string2:
        print("The strings are anagrams.")
    else:
        print("the string are not anagrams.")
else:
    print("The strings are not anagrams.")
    
# 5. Find the first non-repeating character.

string = input("Enter a string: ")

for i in string:
    if string.count(i) == 1:
        print(i)
        break


# 6. Remove all duplicate characters from a string.

string = input("Enter string: ")
result = ""
for i in string:
    if i not in result:
        result +=i
    else:
        pass

print(result)

# 7. Count the frequency of each character.

string = input("Enter the string: ")

check =" "
for i in string:

    if i not in check:

        count = string.count(i)
        print(f"{i} appears {count}")
        check +=i

# 8. Validate a password (min 8 chars, uppercase, lowercase, digit, special character).

password = input("Enter password: ")

if len(password) >=8:
    if (password.islower() >=1)and (password.isupper() >=1):
        print("valid")
    else:
        print("no valid")
else:
    print("Equal or more than 8 characters")

#  9. Capitalize the first letter of each word without using title()

sentencre = input("Enter the sentence: ")
done = ""
for i in sentencre.split():
    done += (i.capitalize()+ " ")

print(done)

# 10. Compress a string: "aaabbc" becomes "a3b2c1" .

string = input("Enter the string: ")
result = ""

for i in string:
    count = string.count(i)
    if i not in result:
        result += (i + str(count))

print(result)