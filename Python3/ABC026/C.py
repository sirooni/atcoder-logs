N = int(input())
B = [int(input())-1 for _ in range(N-1)]

A = [[] for _ in range(N+1)]
for i in range(N-1): A[B[i]].append(i+1)

dp = [-1 for _ in range(N)]

def f(i):
  if dp[i] != -1: return dp[i]
  if len(A[i]) == 0: return 1
  arr = sorted([f(x) for x in A[i]])
  dp[i] = arr[0] + arr[-1] + 1
  return dp[i]

print(f(0))
