# Recursion is a process in which a function calls itself again and again until a stopping condition is reached.
# example of factorial in recursion

def fact(num):
    if num == 1:
        return 1
    else:
        return num * fact(num - 1)
print(fact(5))
    