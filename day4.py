num = int(input("Hello user, please enter in any number: "))

for i in range(1,num +1):
    if not i % 3 == 0 and not i % 5 == 0:
        print(i)

    if i % 5 == 0 and i % 3 == 0:
        print("FizzBuzz")

    elif i % 5 == 0:
        print("Buzz")
    
    elif i % 3 == 0:
        print("Fizz")
