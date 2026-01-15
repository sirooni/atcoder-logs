import math

N = int(input())
R = sorted([int(input()) for _ in range(N)], reverse=True)

ans = 0

for i in range(N):
  s = R[i]**2
  if i%2 == 0: ans += s
  else: ans -= s

ans *= math.pi
print(ans)
