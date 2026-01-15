L, H = map(int, input().split())
N = int(input())

for _ in range(N):
  t = int(input())
  if t <= L: print(L-t)
  elif t <= H: print(0)
  else: print(-1)
