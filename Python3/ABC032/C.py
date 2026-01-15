N, K = map(int, input().split())
S = [int(input()) for _ in range(N)]

l = 0
ans = 0
flg = False

if 0 in S:
  print(N)
else:
  now = 1
  for i in range(N):
    now *= S[i]
    while now > K:
      now /= S[l]
      l += 1
      if l >= len(S):
        flg = True
        break
    if flg:
      ans = 0
      break
    ans = max(ans, i-l+1)
  print(ans)
