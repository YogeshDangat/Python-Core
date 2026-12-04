# Reverse number
def reverse(num):
    rev = 0

    while num > 0:
        rem = num % 10
        rev = rev * 10 + rem
        num = num // 10

    print("Reverse number:", rev)

num = int(input("Enter any number: "))
reverse(num)