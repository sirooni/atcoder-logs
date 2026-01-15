import heapq

N, M, T = map(int, input().split())
A = [int(x) for x in input().split()]

way = [[]] * N
rev = [[]] * N
for _ in range(M):
  a, b, c = map(int, input().split())
  way[a-1].append((b-1, c))
  rev[b-1].append((a-1, c))

INF = 1 << 30

dis = [INF] * N
dis[0] = 0
revdis = [INF] * N
revdis[0] = 0

for i in range(2):
  h = [(0, 0)]
  seen = [False] * N
  while len(h) > 0:
    t, p = heapq.heappop(h)
    if seen[p]: continue
    seen[p] = True
    if i == 0: dis[p] = t
    else: revdis[p] = t
    for d, c in (way if i == 0 else rev)[p]:
      heapq.heappush(h, (t+c, d))

ans = 0
for i in range(N):
  t = dis[i] + revdis[i]
  if t >= T: continue
  ans = max(ans, (T-t) * A[i])

print(ans)
