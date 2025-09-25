num1= int(input("enter the dividend(number to be divided):"))
num2 =int (input("enter the divisor(number to divide by):"))
 
if num2==0:
    print("error: cannot divide by zero!")
    
else:
    quotient = num1 //num2
    remainder = num1% num2

print(f"\nresult:")
print(f"quotient: {quotient}")
print(f"remainder:{remainder}")
