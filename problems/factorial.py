def factorial(n):
    if n == 0:
        return 1
    return n * factorial(n-1)

def fact_iter(n):
    result = 1
    for i in range(1, n+1):
        result *= i
    return result

print(factorial(5))
print(fact_iter(5))
print(fact_iter(7))
