N = int(input())
NG = [ int(input()) for _ in range(3) ]

dp = [[ -1 for _ in range(101) ] for __ in range(N+1) ]

for k in range(101): dp[0][k] = 1
for i in NG:
  if i <= N:
    for k in range(101): dp[i][k] = 0

def note(i, k, v):
  dp[i][k] = 1 if v else 0
  return v

def func(i, k):
  if k < 0 or 100 < k: return note(i, k, False)
  if dp[i][k] != -1: return True if dp[i][k] == 1 else False

  if func(i, k-1): return note(i, k, True)
  if func(i-1, k-1): return note(i, k, True)
  if func(i-2, k-1): return note(i, k, True)
  if func(i-3, k-1): return note(i, k, True)
  return note(i, k, False)

print("YES" if func(N, 100) else "NO")