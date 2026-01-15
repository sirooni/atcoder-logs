W, H, N = map(int, input().split())
l, t, r, b = 0, 0, W, H
for _ in range(N):
  x, y, a = map(int, input().split())
  if a == 1: l = min(max(l, x), r)
  if a == 2: r = max(min(r, x), l)
  if a == 3: t = min(max(t, y), b)
  if a == 4: b = max(min(b, y), t)

print((r-l)*(b-t))