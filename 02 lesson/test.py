num = int(input("please enter number : "))
if num % 3 == 0:
    print("fizz")
elif num % 5 == 0:
    print("buzz")
elif num % 3 == 0 and num % 5 == 0:
    print("fizzBuzz")
else:
    print(num)