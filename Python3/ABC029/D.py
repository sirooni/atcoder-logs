N = input()
L = len(N)


dp = [-1] * L
def memo(i, v):
  dp[i] = v
  return v

def f(i):
  if dp[i] != -1: return dp[i]
  if i == L-1: return memo(i, 1 if int(N[i]) >= 1 else 0)

  res = f(i+1)
  x = int(N[i])
  if x > 1: return memo(i, res + 10**(L-i-1))
  elif x == 1: return memo(i, int(N[i+1:])+1)
  else: return res

ans = 0
for i in range(L):
  print(ans)
  ans += f(i)

print(ans)