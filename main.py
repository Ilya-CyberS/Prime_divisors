# finding which number has the most prime divisors
# taking input from the user

def is_prime(n):
        if n < 2:
                return False

        for i in range(2, (int(n ** 0.5)) + 1):
                if n % i == 0:
                        return False
        return True

numbers = [
        int(input("num1: ")),
        ]

prime_divisors_n = {
        numbers[0]: 0}
prime_divisors = {
        numbers[0]: set()
}

for number in numbers:
        if is_prime(number):
                prime_divisors_n[number] = 1
                prime_divisors[number].add(number)
                continue
        for prime_divisor in range(2, (int(number ** 0.5)) + 1):
                if is_prime(prime_divisor) and number % prime_divisor == 0:
                        prime_divisors_n[number] += 1
                        prime_divisors[number].add(prime_divisor)
                        if is_prime(number / prime_divisor):
                                prime_divisors_n[number] += 1
                                prime_divisors[number].add(prime_divisor)

print(prime_divisors_n)
print(prime_divisors)
