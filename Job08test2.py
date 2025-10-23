def est_triangle(a,b,c):
    return a+b>c or a+c>b or b+c>a
def equilateral(a,b,c):
    return a == b == c
def isocele(a,b,c):
    return a == b or a == c or b == c
def rectangle(a,b,c):
    longueur = sorted([a,b,c])
    return longueur[0]**2 + longueur[1]**2 == longueur[2]**2
def quelconque(a,b,c):
    return  a!=b and a!=c and b!=c

a = 3
b = 4
c = 5

if est_triangle(a,b,c):
    print("Ces 3 longueurs peuvent donner un triangle")
else:
    print("Ces 3 longueurs ne peuvent donner un triangle")
if equilateral(a,b,c):
    print("Ce triangle est equilateral")
else:
    print("Ce triangle n'est pas equilateral")
if isocele(a,b,c):
    print("Ce triangle est un isocele")
else:
    print("Ce triangle n'est pas isocel")
if rectangle(a,b,c):
    print("C'est un triangle rectangle")
else:
    print("Ce triangle n'est pas rectangle")
if quelconque(a,b,c):
    print("Ce triangle est quelconque")
else:
    print("Ce triangle n'est pas quelconque")