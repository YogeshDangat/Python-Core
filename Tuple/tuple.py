#what is tuple in python ?

list1 = [1,2,3,4,3,6,7,5,8]

# find the sum of all elements

# find the even elements
list1 = [1, 2, 3, 4, 3, 6, 7, 5, 8]

sum = 0

for i in list1:
    sum = sum + i

print("Sum of all elements:", sum)

# find the odd elements 
list1 = [1, 2, 3, 4, 3, 6, 7, 5, 8]

for i in list1:
    if i % 2 == 0:
        print(i)
        
# find the element stored in even index
list1 = [1, 2, 3, 4, 3, 6, 7, 5, 8]

for i in list1:
    if i % 2 != 0:
        print(i)
        
# find the element stored in odd index
list1 = [1, 2, 3, 4, 3, 6, 7, 5, 8]

for i in range(len(list1)):
    if i % 2 == 0:
        print(list1[i])
        
# find the square of all elements 
list1 = [1, 2, 3, 4, 3, 6, 7, 5, 8]

for i in range(len(list1)):
    if i % 2 != 0:
        print(list1[i])
        
# find the min valueof given list
list1 = [1, 2, 3, 4, 3, 6, 7, 5, 8]

for i in list1:
    print(i * i)
    
# find the max value of given list
list1 = [1, 2, 3, 4, 3, 6, 7, 5, 8]

print("Minimum value:", min(list1))

# add element in eampty list (using usrt input)
list1 = []

n = int(input("How many elements do you want to add? "))

for i in range(n):
    num = int(input("Enter number: "))
    list1.append(num)

print("Final list:", list1)