N, K = map(int, input().split())
S = input()

dp = [ ["" for _ in range(N)] for __ in range(K+1) ]

for i in range(K+1): dp[i][0] = S[0]

def sf(s):
  flg = True
  c = s[-1]
  res = ""

  for t in s[0:-1]:
    if c < t and flg:
      res += c + t
      flg = False
    else: res += t

  if flg: res += c

  n = 0
  for i in range(len(res)):
    if res[i] != S[i]: n += 1

  return [res, n]

def func(i, j):
  if i < 0 or j < 0: return "z" * (N+1)
  if dp[i][j] != "": return dp[i][j]
#  res = func(i-)
  dp[i][j] = min(func(i, j-1) + S[j], "".join(sf(func(i-2, j-1) + S[j])))
  #print(i, j, dp[i][j])
  return dp[i][j]

for i in range(K+1):
  for j in range(N): dp[i][j] = func(i, j)

#print(dp)

print(func(K, N-1))

print(dp)
