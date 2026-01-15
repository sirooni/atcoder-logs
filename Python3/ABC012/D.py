INF = 1 << 6

N, M = map(int, input().split())
dis = [ [ INF for _ in range(N) ] for __ in range(N) ]

for _ in range(M):
  a, b, c = map(int, input().split())
  dis[a-1][b-1] = c
  dis[b-1][a-1] = c

for i in range(N):
  dis[i][i] = 0

for i in range(N):
  for j in range(N):
    for k in range(N): dis[i][j] = min(dis[i][j], dis[i][k] + dis[k][j])

ans = 0
p = INF

for arr in dis:
  t = max(arr)
  if t < p:
    p = t
    ans = t

print(ans)
