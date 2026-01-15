import queue

N, M = [int(x) for x in input().split()]
a = [input() for _ in range(M)]
b = [[True for _ in range(N)] for __ in range(M)]
start = [0, 0, 0]

for y in range(M):
	for x in range(N):
		if a[y][x] == "S": start = [x, y, 0]

q = queue.Queue()
q.put(start)

ans = -1
while not q.empty():
	p = q.get()
	b[p[1]][p[0]] = False
	for [x, y] in [[p[0]-1, p[1]], [p[0]+1, p[1]], [p[0], p[1]-1], [p[0], p[1]+1]]:
		if x < 0 or x >= N or y < 0 or y >= M: continue
		if a[y][x] == "." and b[y][x]: q.put([x, y, p[2]+1])
		if a[y][x] == "G": ans = p[2]+1
	if ans != -1: break

print(ans)