number = 0
while number <= 20 :
    if (number % 3 ==0) and (number % 5 == 0) :
        print("fizzbuzz")
    elif number % 3 == 0:
        print("fizz")
    elif number % 5 == 0:
        print("Buzz")
    else:  
        print(number)
    break