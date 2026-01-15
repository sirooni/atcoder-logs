S = input()
L = len(S)

def ModPow(N, R, M):
  if R == 0: return 1
  if R%2 == 0: ModPow(N, R//2, M)**2 % M
  return N * ModPow(N, R-1, M)

dp = []
dic = { 0: 1 }
ans = 0
for i in range(L):
  x = int(S[L-i-1])
  dp.append(x if i == 0 else ((x*ModPow(10, i, 2019))%2019 + dp[i-1])%2019)
  if dp[i] in dic:
    ans += dic[dp[i]]
    dic[dp[i]] += 1
  else: dic[dp[i]] = 1
print(ans)