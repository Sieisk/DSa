# Experiment 2: Complexity Drill

def single_loop(n):
    count = 0
    for i in range(n):
        count += 1
    return count  # O(n)

def nested_loop(n):
    count = 0
    for i in range(n):
        for j in range(n):
            count += 1
    return count  # O(n^2)

def triangular_loop(n):
    count = 0
    for i in range(n):
        for j in range(i):
            count += 1
    return count  # O(n^2)

def halving_loop(n):
    count = 0
    while n > 1:
        n //= 2
        count += 1
    return count  # O(log n)


n = 10
print("Single loop:", single_loop(n))
print("Nested loop:", nested_loop(n))
print("Triangular loop:", triangular_loop(n))
print("Halving loop:", halving_loop(n))