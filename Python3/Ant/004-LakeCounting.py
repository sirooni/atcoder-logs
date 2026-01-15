N, M = [int(x) for x in input().split()]
a = [[c != "W" for c in input()] for _ in range(N)]
ans = 0

def dfs(x, y):
	if y >= N or x >= M: return
	if a[y][x]: return
	a[y][x] = True

	dfs(x+1, y-1)
	dfs(x+1, y)
	dfs(x+1, y+1)
	dfs(x, y+1)
	dfs(x-1, y+1)


for y in range(N):
	for x in range(M):
		if not a[y][x]:
			ans += 1
			dfs(x, y)

print(ans)