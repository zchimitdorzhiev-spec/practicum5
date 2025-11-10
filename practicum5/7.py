N, K, M = map(int, input().split())
x = 0
while (K + x) % N != M:
    x += 1
print(x - 1)