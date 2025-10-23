for n in range(1, 101):
    match (n % 3 == 0, n % 5 == 0):
        case (True, True):
            print("FizzBuzz")
        case (True, False):
            print("Fizz")
        case (False, True):
            print("Buzz")
        case (False, False):
            print(n)