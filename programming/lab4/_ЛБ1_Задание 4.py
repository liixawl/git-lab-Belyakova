import math
X = 37.15
Y = -12.55
U = 20.12
a = X ** (1 / 3) + (abs(Y) ** (1 / 4) ** (1 / 3))
b = (abs(Y)) ** 0.5 * math.exp(- (Y + U / 2))
print(a, b)
