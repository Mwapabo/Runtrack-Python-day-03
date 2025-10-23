Num1 = 36

if Num1 % 2 == 0:
    print(f"Le nombre {Num1} est pair")
else:
    print(f"Le nombre {Num1} est impair")


match Num1 % 2:
    case 0:
        print(f"Le nombre {Num1} est pair")
    case _:
        print(f"Le nombre {Num1} est impair")