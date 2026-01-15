N, K = map(int, input().split())
A = [int(x) for x in input().split()]

ans = 0
for i in range(N): ans += A[i] * min(K, i+1, N-i, N-K+1)
print(ans)