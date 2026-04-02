# Experiment 3: Recursive Factorial

def factorial(n):
    if n < 0:
        return "Invalid"
    if n == 0:
        return 1
    return n * factorial(n - 1)


n = 5
print("Factorial of", n, "is", factorial(n))