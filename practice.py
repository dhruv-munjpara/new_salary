# Reverse string without slicing
# text="hello"

# reverse=" "

# for char in text:
#     reverse=char + reverse

# print(reverse)

# Find duplicate elements
# numbers = [1, 2, 3, 2, 4, 5, 1]

# duplicates = set()

# for item in numbers:
#     if numbers.count(item) > 1:
#         duplicates.add(item)

# print(list(duplicates))

# Prime number check
# no=int(input("enter a no"))
# flag=1
# for i in range(2,no):
#     if no%i==0:
#         flag=0
#         break

# if flag==1:
#     print("prime")
# else:
#     print("not prime")


# Palindrome Check

text = input("Enter a string: ")

reverse = ""

for ch in text:
    reverse = ch + reverse

if text == reverse:
    print("Palindrome")
else:
    print("Not Palindrome")


# Fibonacci
# n=10
# a=0
# b=1

# for i in range(n):
#     print(a,end=" ")

#     c=a+b
#     a=b
#     b=c

# Swap 2 numbers without third variable
# a=10
# b=20
# a,b=b,a
# print(a)
# print(b)

# Count vowels
# vowels=["a","e","i","o","u"]
# string="hy my name is dhruv and i am from mumbai"
# count=0
# for ch in string:
#     if ch in vowels:
#         count+=1
# print(count)

# Second largest number
# numbers = [10, 20, 4, 45, 99]

# numbers.sort()
# print(numbers[-2])

# List comprehension question
# Difference between list/tuple/set/dictionary