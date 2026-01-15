N, K = map(int, input().split())
A = [int(x) for x in input().split()]

while True:
	flg = True
	for i in range(N-K):
		if A[i] > A[i+K]:
			[A[i], A[i+K]] = [A[i+K], A[i]]
			flg = False
	if flg: break

ans = True
for i in range(N-1): ans &= A[i] <= A[i+1]
print("Yes" if ans else "No")