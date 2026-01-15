N, M = map(int, input().split())
X, Y = map(int, input().split())
a = [int(x) for x in input().split()]
b = [int(x) for x in input().split()]
a2 = [X+t for t in a]
b2 = [Y+t for t in b]

t = 0
ans = 0
ai = 0
bi = 0
while ai < N or bi < M:
  try:
    while a[ai] < t: ai += 1
    t = a2[ai]
  except: break
  try:
    while b[bi] < t: bi += 1
    t = b2[bi]
    ans += 1
  except: break 

print(ans)
