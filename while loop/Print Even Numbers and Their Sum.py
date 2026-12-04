i = 1
sum = 0

while i <= 10:
    if i % 2 == 0:
        print(i)
        sum = sum + i
    i = i + 1

print("Sum =", sum)

if sum % 2 == 0:
    print("Sum is Even")
else:
    print("Sum is Odd")