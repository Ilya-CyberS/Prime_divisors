# Prime Divisors

This program returns the number of prime divisors of a number.

It calculates the number of prime divisors by checking whether primes from 2 through the square root of the entered number divide it. It also calculates the remaining prime divisors using their corresponding divisors.

For example, for the number 210, the square root is approximately 14.49. The program discards the fractional part and uses 14. It checks the prime numbers from 2 through 14, including 2, 3, 5, 7, 11, and 13, and determines which ones divide 210. It also identifies the corresponding remaining prime divisors.

If the entered number is prime, the program returns 1 because a prime number has only one prime divisor: itself. The number 1 is not prime.

The program can also process up to 10 numbers and return their prime divisors. This functionality is commented out when testing the program. To use it, uncomment the relevant code.
