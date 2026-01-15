W = int(input())
N, K = map(int, input().split())

A = [ [int(x) for x in input().split()] for _ in range(N) ]

dp = [ [ [0 if i == 0 or j == 0 or k == 0 else -1 for k in range(N+1)] for j in range(K+1) ] for i in range(W+1) ]

def memo(i, j, k, v):
  dp[i][j][k] = v
  return v

def func(i, j, k):
  if dp[i][j][k] != -1: return dp[i][j][k]
  if A[k-1][0] > i: return memo(i, j, k, 0)
  v = max(func(i-A[k-1][0], j-1, k-1) + A[k-1][1], func(i, j, k-1))
  return memo(i, j, k, v)

print(func(W, K, N))