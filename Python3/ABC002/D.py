N, M = map(int, input().split())

arr = [ [ 0 for _ in range(N) ] for __ in range(N) ]

for _ in range(M):
  x, y = map(int, input().split())
  arr[x-1][y-1] += 1
  arr[y-1][x-1] += 1

ans = 0
attend = [ False for _ in range(N) ]
for i in range(1, 2**N):
  flg = True
  for j in range(N):
    if i % 2**j == 0: attend[j] ^= True
  for j in range(N):
    for k in range(j+1, N):
      if attend[j] and attend[k]: flg = arr[j][k] == 1
      if not flg: break
    if not flg: break
  if not flg: continue
  res = sum([1 if b else 0 for b in attend])
  if res >= ans: ans = res

print(ans)