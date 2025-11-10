xc = int(input())
yc = int(input())
r = int(input())
x = int(input())
y = int(input())
if (x - xc) ** 2 + (y - yc) ** 2 < r ** 2:
    print('внутри окружности')
elif (x - xc) ** 2 + (y - yc) ** 2 > r ** 2:
    print('располагается за ее пределами')
else:
    print('лежит на окружности')