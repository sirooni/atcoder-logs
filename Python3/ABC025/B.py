N, A, B = map(int, input().split())

ans = 0
for _ in range(N):
  c, d = input().split()
  d = min(max(int(d), A), B)

  if c == "East": ans += d
  else: ans -= d

if ans > 0: print("East", ans)
elif ans < 0: print("West", -ans)
else: print(0)
