import sys
sys.setrecursionlimit(1 << 30)

N, W = map(int, input().split())
arr = [[int(x) for x in input().split()] for _ in range(N)]

dp = [[-1 for _ in range(N+1)] for __ in range(W+1)]
for i in range(N+1): dp[0][i] = 0
for i in range(W+1): dp[i][0] = 0

def func(k, i):
  if dp[k][i] != -1: return dp[k][i]
  if k-arr[i-1][1] < 0: return memo(k, i, max(func(k-1, i), func(k, i-1)))
  return memo(k, i, max([func(k-1, i), func(k, i-1), func(k-arr[i-1][1], i-1) + arr[i-1][0]]))

def memo(k, i, v):
  dp[k][i] = v
  return v

print(func(W, N))