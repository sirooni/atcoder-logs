C = [int(x) for x in input().split()]
A = int(input())
v = [1, 5, 10, 50, 100, 500]

ans = 0
for i in range(6):
	n = min(A // v[5-i], C[5-i])
	ans += n
	A -= v[5-i] * n

print(ans)