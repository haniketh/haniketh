num1= float(input("enter the first number"))
num2=float(input ("enter the  second number"))



#addition
sum_result =num1+num2
print(f"addition:{num1}+{num2}={sum_result}")

#subtraction
sub_result =num1-num2
print(f"subraction:{num1}-{num2}={sub_result}")

#multiplication
mul_result=num1*num2
print(f"multplication:{num1}*{num2}={mul_result}")

#division
if num2!=0:
 div_result= num1/num2
print(f"division:{num1}/{num2}={div_result}")
else:
print("division by zero is not allowed.")
 
