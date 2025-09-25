#problem :2
def check_even_or_odd(number):
    if number % 2 == 0:
        print(f"{number} is even.")
    else:
        print(f"{number} is odd.")


#problem 3
def factorial(n):
    if n < 0:
        return "Factorial is not defined for negative numbers."
    elif n == 0 or n == 1:
        return 1
    else:
        result = 1
        for i in range(2, n + 1):
            result *= i
        return 
        

    #problem 4
def factorial(n):
    if n == 0 or n == 1:
        return 1
    else:
        return n * factorial(n - 1)


#problem 5
def reverse_string(s):
    return s[::-1]

#problem 6
def count_vowels(s):
    vowels = "aeiouAEIOU"
    count = 0
    for char in s:
         if char in vowels:
            count += 1
    return count
