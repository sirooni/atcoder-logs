import queue

dx = [ -1, 0, 1, 0 ]
dy = [ 0, -1, 0, 1 ]


R, C = map(int, input().split())
sp = [int(x)-1 for x in input().split()]
gp = [int(x)-1 for x in input().split()]

A = [input() for _ in range(R)]

time = []

for y in range(R):
  arr = []
  for x in range(C):
    arr.append([ -1, False if A[y][x] == "." else True ])
  time.append(arr)

time[sp[0]][sp[1]] = [ 0, True ]

q = queue.Queue()
q.put(sp)

while not q.empty():
  p = q.get()
  px = p[0]
  py = p[1]
  t = time[py][px][0]
  for i in range(4):
    nx = px + dx[i]
    ny = py + dy[i]
    if nx < 0 or nx >= C or ny < 0 or ny >= R: continue
    if not time[ny][nx][1]:
      time[ny][nx][0] = t + 1
      time[ny][nx][1] = True
      q.put([nx, ny])
      
print(time[gp[0]][gp[1]][0])