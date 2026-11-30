
N, Y = map(int, input().split())

for x in range(N + 1):
    for y in range(N + 1 - x):
        for z in range(N + 1 - x - y):
            if x + y + z == N and 10000 * x + 5000 * y + 1000 * z == Y:
                print(x, y, z)
                exit()

print(-1, -1, -1)
