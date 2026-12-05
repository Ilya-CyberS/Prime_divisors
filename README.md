# Prime_divisors
This program returns the number of prime divisors of a number.

This program calculates the number of prime divisors by checking which prime numbers from 2 to the square root of the number divide it. It also calculates the remaining prime divisors (corresponding divisors) by dividing the found prime divisors into the number that you enter, and then it checks to see whether the result is also a prime number. For example, the square root of 35 is 5.9, so it checks to see which prime numbers from 2 to 5 are divisors of 35, and it finds only 5. However, 7 is also a prime divisor of 35, so it divides 35 by 5 (the found prime divisor), and the result is 7. Since 7 is a prime number, it is also a prime divisor of 35. You also don't need to worry about numbers that have repeated prime factors; my program can handle that.

Another example: The entered number is 210. We calculate the square root of 210, which is 14.49 (the program counts the integer part, so it uses 14). The program checks which prime numbers are between 2 and 14 (it also includes 14). The loop starts from 2. Since 2 is a prime number and also a prime divisor of 210, it adds 1 to the number of prime divisors of 210 (it uses a dictionary). Then it checks the corresponding prime divisors: 210/2 is 105, but 105 is not a prime divisor, so it doesn't add anything to the number of prime divisors of 210. This process continues until it reaches 14. After processing 14, the loop ends, and the program returns the prime divisors of 210.

If the number that you enter is a prime number, it returns 1, because a prime number has only two divisors: 1 and itself. Since 1 is not a prime number, the only prime divisor of a prime number is itself (it has only 1 prime divisor, which is why it returns 1). If the number that you enter has, for example, 3 prime divisors, it returns 3. For example, 100 has 2 prime divisors, 2 and 5, so it returns 2.

There is one more thing about the code. This program can actually take up to 10 numbers and return their prime divisors, but I commented them out when I was testing it. You can activate this ability by removing those comments from the code. If you know even a little about Python, you can change the code in a way that it takes even more than 10 numbers, because the way it takes the input and prints the output is very simple.

e.g:
input: 100
output:
{100: 2} # it has 2 prime divisors
{100: {2, 5}} # its prime divisors are 2 and 5
