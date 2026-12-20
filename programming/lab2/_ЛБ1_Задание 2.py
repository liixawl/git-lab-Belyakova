import math
k = float(input())
y = float(input())
a = math.log(k - y) + y**4
b = math.exp(y) + 2.355 * k**2
u = a / b
print (u)
