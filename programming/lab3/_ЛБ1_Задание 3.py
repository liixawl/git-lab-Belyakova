import math
x = float(input())
P = 1
b = math.sin(P**2 + x**3)
a = math.exp(abs(x)**0.5)
y = a**3 / b**2
print(b, a, y)
