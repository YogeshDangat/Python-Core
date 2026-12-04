# Lambda function is a ananyomous fuction which is used to perform small unit operation we can perform 

# possitive and negative

check = lambda num: "Positive" if num > 0 else "Negative"
print(check(10))


# Even or Odd

check = lambda num: "Even" if num % 2 == 0 else "Odd"
print(check(10))


# Find the greatest number
greatest = lambda a, b, c: a if a > b and a > c else b if b > c else c

print(greatest(10, 20, 30))

# Check positive, negative or zero

check = lambda num: "Positive" if num > 0 else "Negative" if num < 0 else "Zero"

print(check(10))
print(check(-5))
print(check(0))