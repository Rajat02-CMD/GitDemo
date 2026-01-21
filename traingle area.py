gia = float(input("first side of triangle:"))
b = float(input("second side of triangle:"))
c = float(input("third side of triangle:"))
s = (a+b+c)/2
area =(s*(s-a)*(s-b)*(s-c))**0.5
print ("area of triangle",round (area,3))

