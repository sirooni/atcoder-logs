N, M = map(int, input().split())
A = [int(x) for x in input().split()]

num = 0
total = sum(A)
t = total / (4*M)
for p in A: num += 1 if p >= t else 0

print("Yes" if num >= M else "No")