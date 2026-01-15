INF = 1 << 30

N, M = map(int, input().split())

dis = [ [0 if i == j else INF for i in range(N)] for j in range(N) ]
for _ in range(M):
  a, b = map(int, input().split())
  dis[a-1][b-1] = 1
  dis[b-1][a-1] = 1

for k in range(N):
  for i in range(N):
    for j in range(N): dis[i][j] = min(dis[i][j], dis[i][k] + dis[k][j])

for i in range(N):
  print(dis[i].count(2))
