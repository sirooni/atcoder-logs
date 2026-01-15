H, W, K = map(int, input().split())
S = [ input() for _ in range(H) ]

cut = { "x": [], "y": [] }
countDP = [ [-1 for _ in range(W)] for __ in range(H) ]
ans = 0

def countF(l, r, t, b):
  x0 = 0
  y0 = 0
  for x in cut["x"]:
    if l < x and x < r:
      x0 = x
      l = x
  for y in cut["y"]:
    if t < y and y < b:
      y0 = y
      t = y

  if l == x0 and t == y0:
    if countDP[b][r] != -1: return countDP[b][r]
    countDP[b][r] = 0
    for i in range(b+1): countDP[b][r] += S[i][:r+1].count("1")
    return countDP[b][r]
  else:
    return countF(0, r, 0, b) - countF(0, l, 0, b) - countF(0, r, 0, t) + countF(0, l, 0, t)

def solve(l, r, t, b):
  c1 = 0
  c2 = 0
  for y in range(t+1, b+1):
    if y in cut["y"]: continue
    if countF(l, r, t, y) > K:
      c1 = countF(l, r, t, y-1)
      break
  for x in range(l+1, r+1):
    if x in cut["x"]: continue
    if countF(l, x, t, b) > K:
      c2 = countF(l, x-1, t, b)
      break

  if c1 == c2 == 0: return 0
  elif c1 >= c2: cut["y"].append(y)
  else: cut["x"].append(x)

  return solve(l, r, t, b) + 1

print(solve(0, W-1, 0, H-1))

