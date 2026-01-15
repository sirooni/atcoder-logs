X, Y, A, B, C = map(int, input().split())
p = sorted([int(x) for x in input().split()], reverse=True)
q = sorted([int(x) for x in input().split()], reverse=True)
r = sorted([int(x) for x in input().split()], reverse=True)

ans = 0
pi = min(X, len(p))
qi = min(Y, len(q))
ri = X-pi + Y-qi

ans += sum(p[0:pi])
ans += sum(q[0:qi])
ans += sum(r[0:ri])

while ri < len(r):
  if pi == 0 and qi == 0: break
  if pi == 0:
    if q[qi-1] > r[ri]: break
    ans += r[ri] - q[qi-1]
    ri += 1
    qi -= 1
  elif qi == 0:
    if p[pi-1] > r[ri]: break
    ans += r[ri] - p[pi-1]
    ri += 1
    pi -= 1
  else:
    v = min(p[pi-1], q[qi-1], r[ri])
    if v == p[pi-1]:
      ans += r[ri] - p[pi-1]
      ri += 1
      pi -= 1
    if v == q[qi-1]:
      ans += r[ri] - q[qi-1]
      ri += 1
      qi -= 1
    else: break

print(ans)

