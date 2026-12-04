num = int(input("Enter any number: "))

temp = num
rev = 0

while num > 0:
    rem = num % 10
    rev = rev * 10 + rem
    num = num // 10

if (temp == rev):
    print("given number is Palindrome")
else:
    print("given number is Not Palindrome number")