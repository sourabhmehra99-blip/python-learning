# 1. Remove duplicates from a list using a set.

lst = [1,2,3,4,5,6,7,8,9,1,2,3]

print("The original list is:")
print(lst)
lst = set(lst)
print("The Removed duplicates lsit is:")
lst = list(lst)
print(lst)

# 2. Find the union, intersection and difference of two sets.

set1 = {1,2,3,4,5}
set2 = {4,5,6,7,8}

print("The union of the two sets is:",set1.union(set2))
print("The intersection of the two sets is:",set1.intersection(set2))  
print("The difference of the two sets is:",set1.difference(set2))

# 3. Find the symmetric difference of two sets.

set1 = {1,2,3,4,5}
set2 = {4,5,6,7,8}

print("The symmetric difference of the two sets is:\n",set1.symmetric_difference(set2))

# 4. Check whether one set is a subset or superset of another.

set1 = {1,2,3,4,5}
set2 = {4,5}

print("Is set2 a subset of set1?",set2.issubset(set1))
# meaning set2 is a subset of set1 if all elements of set2 are present in set1.
print("Is set1 a superset of set2?",set1.issuperset(set2))
# meaning set1 is a superset of set2 if all elements of set2 are present in set1.

# 5. Find the elements that appear in exactly one of two lists.

lst1 = [1,2,3,4,5]
lst2 = [4,5,6,7,8]

lst1 = set(lst1)
lst2 = set(lst2)

new_lst = lst1.symmetric_difference(lst2)
print(new_lst)


# 6. Check whether a list contains any duplicates.

lst = [1,2,3,4,5,6,7,8,9,1,2,3]

set1 = set(lst)
set1 = list(set1)

if set1 == lst:
    print("The list does not contain any duplicates.")
else:
    print("The list contains duplicates.")

# 7. Find the common characters between two strings.

str1 = input("Enter the first string: ")
str2 = input("Enter the second string: ")

set1 = set(str1)
set2 = set(str2)

common_chars = set1.intersection(set2)
common_chars = list(common_chars)
print("The common characters between the two strings are:",common_chars)


# 8. Given a string, check whether it is a pangram using sets.

string = input("enter the string: ")

set1 = set("abcdefghijklmnopqrstuvwxyz")

set2 = set(string.lower())

if set1.issubset(set2):
    print("The string is a pangram.")
else:   
    print("The string is not a pangram.")

#  9. Find the unique words in a sentence.

str = input("enter the string: ").split()

for i in str:
    if str.count(i) ==1:
        print(i)

##10. What is the difference between remove() and discard() ? Demonstrate both.

set1 = {1,2,3,4,5}

set1.remove(9)
# i gives error if element was not there
print(set1)
set1.discard(9)
# i does not give error if elements was not there
print(set1)
