# 1. Find the largest and smallest numbers without using max() and min() .

numbers = [int(x) for x in input("Enter numbers separated by space: ").split()]

largest = max(numbers)
smallest = min(numbers)

print(f"The largest number is: {largest}")
print(f"The smallest number is: {smallest}")

# 2. Find the second largest element.

numbers = [int(x) for x in input("Enter numbers separated by space: ").split()]

largest = max(numbers)
numbers.remove(largest)

second_largest = max(numbers)
print(f"The second largest number is: {second_largest}")

# 3. Remove duplicates while preserving order.

numbers = [int(x) for x in input("Enter numbers : ").split()]

unique_numbers = []
for num in numbers:
    if num not in unique_numbers:
        unique_numbers.append(num)

print("Unique numbers:", unique_numbers)

# 4. Reverse a list without using reverse() or slicing.

numbers = [int(x) for x in input("Enter numbers: ").split()]

for i in range(len(numbers),0,-1):
    print(numbers[i-1], end=" ")

# 5. Rotate a list by K positions.

numbers = [int(x) for x in input("Enter numbers: ").split()]
k = int(input("Enter the number of positions to rotate: "))

if k < len(numbers):
    rotate = numbers[k:] + numbers[:k]
    print("the Rotated list: ",rotate)
else:
    print("the k number is greater than the length of the list")

# 6. Merge two sorted lists into one sorted list.

lst1 = ([int(x) for x in input("Enter first sorted list: ").split()])
lst2 = ([int(x) for x in input("Enter second sorted list: ").split()])

merged_list =lst1 + lst2
merged_list = sorted(merged_list)
print("Merged sorted list:", merged_list)

# 7. Find the common elements between two lists.

lst1 = [int(x) for x in input("Enter first list: ").split()]
lst2 = [int(x) for x in input("Enter second list: ").split()]

common_elements = list(set(lst1) & set(lst2))
print("Common elements:", common_elements)

#  8. Separate even and odd numbers into two lists.
numbers = [int(x) for x in input("Enter numbers: ").split()]

if len(numbers) > 0:
    even_numbers = [num for num in numbers if num % 2 == 0]
    odd_numbers = [num for num in numbers if num % 2 != 0]

    print("Even numbers:", even_numbers)
    print("Odd numbers:", odd_numbers)

# 9. Find the sum of all elements, then the average of a marks list.

marks = [int(x) for x in input("Enter marks: ").split()]

sum_marks = sum(marks)
average = sum_marks / len(marks) if len(marks) > 0 else 0

print(f"Sum of marks: {sum_marks}")
print(f"Average of marks: {average}")

# 10. Move all zeros to the end of a list.

numbers = [int(x) for x in input("Enter numbers: ").split()]

lst = []
zero = []
for i in numbers:
    if i != 0:
        lst.append(i)
    else:
        zero.append(i)

print(f"the final list : {lst + zero}")

