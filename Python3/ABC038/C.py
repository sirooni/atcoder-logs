N = int(input())
a = [int(x) for x in input().split()]

dp = [-1] * (N+1)
dp[0] = 0
def func(i):
  if dp[i] != -1: return dp[i]
  dp[i] = func(i-1) + i
  return dp[i]

n = 0
ans = 0
for i in range(N-1):
  if a[i] < a[i+1]:
    n += 1
    ans += n
  else:
    n = 0
    ans += 1

print(ans)