

i = -10  # starting point (can be any integer)

while True:
    i += 1  # increment
    
    if i < 0:
        continue  # skip negative numbers

    if i % 3 == 0:
        continue  # skip multiples of 3

    print(i)

    # Optional: stop the loop after some condition
    if i > 20:
        break
while True:
    user_input=input("enter 'exit' to stop:")
    if user_input=='exit':
        print("exiting loop...")
        break
    print("you entered:",user_input)

