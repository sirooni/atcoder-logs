N, M = map(int, input().split())

if N*2 > M or N*4 < M: print(-1, -1, -1)
else:
  a = 0
  b = N*4 - M
  c = N - b

  if b >= 2:
    p = b // 2
    b %= 2
    a += p
    c += p

  t = N - (a+b+c)

  if t > 0:
    p = min(c, t)
    c -= p
    a += 2*p
    t -= p

  if t < 0:
    t *= -1
    p = min(a//2, t)
    a -= p*2
    c += p
    t -= p

  print(a, b, c)