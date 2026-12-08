# 1. Create a list of squares of numbers 1 to 20 using comprehension.

squares = [x**2 for x in range(1,21)]
print(squares)

## 2. Filter only even numbers from a list using comprehension.
even = [x for x in range(1,21) if x%2==0]
print(even)

# 3. Create a list of tuples (n, n**2) for 1 to 10.

lst = []

for i in range(1,11):
    tup = (i,i**2)
    lst.append(tup)

print(lst)

# 4. Flatten a 2D list using comprehension.

lst = [[1,2,3],
       [4,5,6],
       [7,8,9]]

lst = [i for row in lst for i in row]
print(lst)

# lst2 = []
# for i in lst:
#     for j in i:
#         lst2.append(j)
        

# print(lst2)

##5. Transpose a matrix using comprehension.

mat = [[1,2],
       [3,4],
       [5,6]]

transpose = [i for i in mat]

# 6. Swap two values using tuple packing and unpacking.

a = 6
b = 4

print("Before swapping ")
print("a = ",a,"\nb = ",b)
a,b = b,a
print("After swapping")
print("a = ",a,"\nb = ",b)

# 7. Unpack a, *b, c = (1, 2, 3, 4, 5) and print each variable.

a, *b, c = (1, 2, 3, 4, 5)

print("The a variable:",a)
print("The b variable:",b)
print("The c variable:",c)

# 8. Find the index of an element in a tuple and count its occurrences. 

tup = tuple(int(x) for x in input("Enter elements:").split())

element = int(input("Enter the element: "))

index = tup.index(element)
count = tup.count(element)
print("The index of the element is:",index)
print("The count of the element is:",count)

# 9. Sort a list of tuples by the second element.

lst = [(1, 3), (2, 1), (3, 2), (4, 8)]
sorted_lst = sorted(lst, key=lambda x: x[1])
print(sorted_lst)

# 10. Explain why tuples are immutable. Show what happens when you modify one, and
#how to "change" a tuple.

tup = (1, 2, 3, 4, 5)
print("Before modification:", tup)

lst = list(tup)

lst[0] = 10

tup = tuple(lst)
print("After modification:", tup)

