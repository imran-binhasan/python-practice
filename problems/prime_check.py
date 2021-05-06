def is_prime(n):
    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False
    return True

for num in [2, 3, 4, 5, 17, 19, 20]:
    print(f"{num} is prime: {is_prime(num)}")
