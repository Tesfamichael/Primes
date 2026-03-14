def sieve_of_eratosthenes(limit):
    is_prime = bytearray([1]) * (limit + 1)
    is_prime[0] = is_prime[1] = 0
    for i in range(2, int(limit**0.5) + 1):
        if is_prime[i]:
            is_prime[i*i::i] = bytearray(len(is_prime[i*i::i]))
    return [i for i, v in enumerate(is_prime) if v]


def first_n_primes(n):
    if n < 1:
        return []
    # Estimate upper bound using prime number theorem: p_n ≈ n * (ln(n) + ln(ln(n)))
    if n < 6:
        limit = 15
    else:
        from math import log
        limit = int(n * (log(n) + log(log(n)))) + 3

    primes = sieve_of_eratosthenes(limit)
    # Extend if estimate was too low
    while len(primes) < n:
        limit *= 2
        primes = sieve_of_eratosthenes(limit)

    return primes[:n]


if __name__ == "__main__":
    try:
        n = int(input("Enter the number of primes to print: "))
        if n < 1:
            print("Please enter a positive integer.")
        else:
            primes = first_n_primes(n)
            print(f"\nFirst {n} prime numbers:")
            print(primes)
    except ValueError:
        print("Invalid input. Please enter a valid integer.")
