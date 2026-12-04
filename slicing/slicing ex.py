#slicing means we can access multiple elements of variable
#Every slicing indexing start with o by defaul
#There arew two ways 1st [start:end], 2nd [start:end:step]

a = [10, 20, 33.3, 40,60, 80]
print (a[:4])
print (a[2:4])
print (a[:])
print (a[::-1])

# slicing string
str = "python_language"
print(str[1:12:3])

str2 = "hello"
print(str[-3:1])
print(str[-4:-1])
print(str[-5:-3])
print(str[-4:])
print(str[:-1])
