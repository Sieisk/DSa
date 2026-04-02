# Experiment 4: Fibonacci

# Naive
calls_naive = 0
def fib_naive(n):
    global calls_naive
    calls_naive += 1
    if n <= 1:
        return n
    return fib_naive(n-1) + fib_naive(n-2)

# Memoized
calls_memo = 0
memo = {}
def fib_memo(n):
    global calls_memo
    calls_memo += 1
    if n in memo:
        return memo[n]
    if n <= 1:
        return n
    memo[n] = fib_memo(n-1) + fib_memo(n-2)
    return memo[n]


n = 10
print("Naive:", fib_naive(n), "Calls:", calls_naive)
print("Memo:", fib_memo(n), "Calls:", calls_memo)