def is_prime(n):

    if n <= 1:
        return False
    for i in range(2, n):
        if n % i == 0:
            return False

    return True


def primes_between(a, b):

    prime = []
    for i in range(a, b + 1):
        if is_prime(i):
            prime.append(i)

    return prime


print(is_prime(29), is_prime(21))
print(primes_between(10, 30))
