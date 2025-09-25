#prime number using wile from 100 to 500 :
num=1
while num<=500:
    if num>1:
        is_prime =True
        i=2
        while i<=num // 2:
            if num%i==0:
            
                i+=1
                if is_prime:
                    print(num)
                    num=+1


num= int(input("enter a number:"))
print(f"\multiplication table of {num}\n")
for i in range (1,11):print (f"{num}*{i}={num*i}")


sum=0
for i in range (1,6):
    sum += i
    print("sum:",sum)




