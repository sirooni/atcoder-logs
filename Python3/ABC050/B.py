N = int(input())
T = [int(x) for x in input().split()]
M = int(input())

total = sum(T)
for p, x in [map(int, input().split()) for _ in range(M)]: print(total-T[p-1]+x)