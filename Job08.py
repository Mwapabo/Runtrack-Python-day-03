a = 3
b = 4
c = 5
if a + b > c or a + c > b or b + c > a:
    print("Ces 3 longueurs peuvent donner un triangle")
else:
    print("Ces 3 longeurs ne peuvent donner un triangle")

if a == b == c:
    print("Ce triangle est equilateral")
else:
    print("Ce triangle n'est pas equilateral")

if a == b or a == c or b == c:
    print("Ce triangle est isocele")
else:
    print("Ce triangle n'est pas isocele")

if (a**2)+(b**2) == (c**2) or (a**2)+(c**2) == (b**2) or (b**2)+(c**2) == (a**2):
    print("Ce triangle est rectangle")
else:
    print("Ce triangle n'est pas rectangle")

if a != b and a != c and b != c:
    print("Ce triangle est quelconque")
else:
    print("Ce triangle n'est pas quelconque")
