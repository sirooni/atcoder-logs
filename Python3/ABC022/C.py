N, M = map(int, input().split())
INF = 1 << 30

dis = [[0 if i == j else INF for i in range(N)] for j in range(N)]
arr = []
for _ in range(M):
  a, b, l = map(int, input().split())
  if a == 1: arr.append([b-1, l])
  else:
    dis[a-1][b-1] = l
    dis[b-1][a-1] = l

for k in range(N):
  for i in range(N):
    for j in range(N): dis[i][j] = min(dis[i][j], dis[i][k] + dis[k][j])

ans = INF
for i in range(len(arr)):
  for j in range(i+1, len(arr)):
    a = arr[i][0]
    b = arr[j][0]
    ans = min(ans, arr[i][1]+dis[a][b]+arr[j][1])

print("-1" if ans >= INF else ans)