N = int(input())
A = [int(x) for x in input().split()]

dp = [-1] * N
dp[0] = 0
dp[1] = abs(A[1] - A[0])

for i in range(2, N): dp[i] = min(dp[i-2]+abs(A[i-2]-A[i]), dp[i-1]+abs(A[i-1]-A[i]))

print(dp[N-1])