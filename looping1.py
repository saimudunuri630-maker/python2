
#  1. Print Numbers from 1 to n
#  Question: Write a program to print numbers from 1 to n. Explanation: Use a loop starting from 1 to n and print each number. - Input: n = 5 - Output: 1 2 3 4 5
# n=int(input("enter a number"))
# for i in range(1,n+1):
#     print(i)

# 2. Print Numbers from m to n
# Question: Write a program to print numbers from m to n. Explanation: Loop from m to n and print values. - Input: m = 3, n = 7 - Output: 3 4 5 6 7
# m=3
# n=7
# for i in range(m, n+1):
#     print(i)

# 3. Print Numbers from n to 1 in Reverse
# Question: Write a program to print numbers in reverse from n to 1. Explanation: Use a loop starting from n and decrement to 1. - Input: n = 5 - Output: 5 4 3 2 1
# n=5
# for i in range (n,0,-1):
#     print(i)
# 4. Print Numbers from n to m in Reverse
# Question: Write a program to print numbers from n to m in reverse. Explanation: Start from n and go down to m. - Input: n = 10, m = 6 - Output: 10 9 8 7 6
# m=10
# n=5
# for i in range(n,m-1,-1):
#     print(i)
# 5. Sum of n Natural Numbers
# Question: Write a program to calculate the sum of first n natural numbers. Explanation: Use formula or loop to sum from 1 to n. - Input: n = 5 - Output: 15
# n=1
# for i in range(1,5+1):
#     sum=sum+i
#     print()
# 6. Factorial of a Number
# Question: Write a program to find the factorial of a number. Explanation: Multiply all numbers from 1 to n. - Input: n = 5 - Output: 120
# n=5
# fact=1
# for i in range(1,n+1):
#     fact*=i
#     print(fact)
# 7. Sum of m to n Numbers
# Question: Write a program to find the sum of all numbers from m to n. Explanation: Loop from m to n and add values. - Input: m = 3, n = 6 - Output: 18
# m=3
# n=6
# sum=1
# for i in range(m,n+1):
#     sum+=i
#     print(sum)
# 8. Product of m to n Numbers
# Question: Write a program to find the product of numbers from m to n. Explanation: Loop from m to n and multiply values. - Input: m = 2, n = 4 - Output: 24
m=2
n=4
product=1
for i in range (m,n+1):
    product*=i
    print(product)
#9. Print Factors of a Number
# Question: Write a program to print all factors of a given number. Explanation: Check divisibility of number from 1 to n. - Input: n = 6 - Output: 1 2 3 6
m=5
for i in range (1,m+1):
    if m%i==0:
        print(i)
#10. Count of Factors
# Question: Write a program to count how many factors a number has. Explanation: Increment count when divisible. - Input: n = 6 - Output: 4
m=5
count=0
for i in range (1,m+1):
    if m%i==0:
        count+=1
        print(i)
# 11. Prime Number Check
# Question: Check if a number is prime. Explanation: A number is prime if it has exactly 2 factors. - Input: n = 7 - Output: Prime
n=7
count=0
for i in range (1,n+1):
    if n%i==0:
        count+=1
        if count == 2:
            print ("prime")
        else:
            print("not prime")
# Even Numbers from m to n
#Question: Print all even numbers between m and n. Explanation: Use loop and check if divisible by 2. - Input: m = 3, n = 10 - Output: 4 6 8 10
m=2
n=8
for i in range (m,n+1):
    if i%2==0:
        print(i)

#13. Odd Numbers from m to n
#Question: Print all odd numbers between m and n. Explanation: Check if number % 2 != 0. - Input: m = 3, n = 10 - Output: 3 5 7 9
m=2
n=8
for i in range (m,n+1):
    if i%2!=0:
        print(i)
#14. Count of Even and Odd Numbers
#Question: Count how many even and odd numbers are in the range m to n. Explanation: Use counters for even and odd. - Input: m = 3, n = 7 - Output: Even = 2, Odd = 3
m=2
n=8
even_count=0
odd_count=0
for i in range (m,n+1):
    if i%2==0:
        print(even_count+=1)
    else:
        print(odd_count+=1)
#15. Reverse a String
#Question: Reverse a given string. Explanation: Use slicing or loop. - Input: “hello” - Output: “olleh”
m="madam"
for i in m[::-1]:
    print(i)
#16. Check for Palindrome String
#Question: Check if a string is a palindrome. Explanation: Compare string with its reverse. - Input: “madam” - Output: Palindrome
m="madam"
for i in m[::-1]:
    print("palindrome")
else:
    print("not palindrome")
#17. Sum of Digits
#Question: Calculate the sum of digits of a number. Explanation: Use loop and % 10 to extract digits. - Input: 123 - Output: 6
n=123
sum=0
while n>0:
    sum+=n%10
    n//=10
print(sum)
#18. Product of Digits
#Question: Calculate the product of digits. Explanation: Multiply digits extracted from number. - Input: 123 - Output: 6
n=123
prod=1
while n>0:
    prod*=n%10
    n//=10
print(prod)
#19. Armstrong Number Check
#Question: Check if a number is an Armstrong number. Explanation: Sum of cube of digits equals the number. - Input: 153 - Output: Armstrong number
n=int(input())
arm=n
sum=0
while arm>0:
    digit= arm%10
    sum=sum+digit**3
    arm=arm//10
if sum==n:
    print("armstrong number")
else:
    print("not armstrong number")

#20. Reverse a Number
#Question: Reverse the digits of a number. Explanation: Use loop with % and // to reverse. - Input: 123 - Output: 321


n = int(input("Enter a number: "))
reverse = 0

while n > 0:
    digit = n % 10
    reverse = reverse * 10 + digit
    n = n // 10

print("Reverse =", reverse)

#21. Palindrome Number Check
#Question: Check if a number is a palindrome. Explanation: Compare number with its reverse. - Input: 121 - Output: Palindrome
n = int(input())
rev = int(str(n)[::-1])

if n == rev:
    print("Palindrome")
else:
    print("Not Palindrome")

#22. Count Vowels in String
#Question: Count number of vowels in a string. Explanation: Loop and check for a, e, i, o, u. - Input: “apple” - Output: 2
n="varma"
count=0
for i in n:
    if i in "AEIOUaeiou":
        count+=1
        print(count)

#23. Count Consonants in String
#Question: Count consonants in a string. Explanation: Check for alphabetic characters not vowels. - Input: “apple” - Output: 3
n="varma"
count=0
for i in n:
    if i not in "AEIOUaeiou" and i!=" ":
        count+=1
        print(count)
#24. Count Vowels and Consonants
#Question: Count vowels and consonants in input string. Explanation: Maintain two counters. - Input: “apple” - Output: Vowels = 2, Consonants = 3
s = input()
vowels=0
consonants=0
for i in s:
    if i in "aeiouAEIOU":
        vowels += 1
    elif i not in "aeiouAEIOU ":
        consonants += 1
print("vowels")
print("consonants")
#25. Perfect Number Check
#Question: Check if a number is perfect. Explanation: Sum of proper divisors equals the number. - Input: 28 - Output: Perfect number
n=28
sum=0
for i in range(1,n):
    if n%i==0:
        sum+=i
if sum==n:
    print("prefect number")
else:
    print("not prefect number")
#26. Neon Number Check
#Question: Check if a number is a neon number. Explanation: Square the number, sum digits, match original. - Input: 9 - Output: Neon number
n=9
s=n*n
sum=0
while s>0:
    d=s%10
    sum=sum+d
    s=s//10
if sum==n:
    print("neon number")
else:
    print("not a neon number")
#27. Strong Number Check
#Question: Check if a number is a strong number. Explanation: Sum of factorial of digits equals the number. - Input: 145 - Output: Strong number
n = 145
temp = n
sum = 0
while temp > 0:
    digit = temp % 10
    fact = 1
    for i in range(1, digit + 1):
        fact = fact * i

    sum = sum + fact
    temp = temp // 10
if sum == n:
    print("Strong Number")
else:
    print("Not a Strong Number")
#28. Harshad Number Check
#Question: Check if a number is divisible by the sum of its digits. Explanation: Calculate digit sum and check divisibility. - Input: 18 - Output: Harshad number
n = 18
temp = n
sum = 0
while temp > 0:
    digit = temp % 10
    sum = sum + digit
    temp = temp // 10

if n % sum == 0:
    print("Harshad Number")
else:
    print("Not a Harshad Number")
#29. Fibonacci Series
#Question: Print the Fibonacci series up to n terms. Explanation: Start with 0, 1 and continue with sum of last two. - Input: n = 5 - Output: 0 1 1 2 3
n = int(input())
a = 0
b = 1
for i in range(n):
    print(a)
    a, b = b, a + b

330. Check for Neon Number (Repeated)
#Question: Again, check for a neon number (example). Explanation: Square number and sum digits. - Input: 9 - Output: Neon number
n = 9
square = n * n
temp = square
sum = 0

while temp > 0:
    digit = temp % 10
    sum = sum + digit
    temp = temp // 10
if sum == n:
    print("Neon Number")
else:
    print("Not a Neon Number")



