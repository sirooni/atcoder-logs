import sys
sys.setrecursionlimit(10**6)

H, W = map(int, input().split())
arr = [[0]*(W+2)] + [[0]+list(map(int, input().split()))+[0] for _ in range(H)] + [[0]*(W+2)]
dp = [[-1] * (W+2) for _ in range(H+2)]

MOD = 10**9 + 7
d = [[0,1], [1,0], [0,-1], [-1,0]]

def memo(x, y, v):
  dp[y][x] = v
  return v

def func(x, y):
  if dp[y][x] != -1: return dp[y][x]
  res = 0
  for i in range(4):
    nx = x + d[i][0]
    ny = y + d[i][1]
    if arr[y][x] < arr[ny][nx]:
      res += func(nx, ny) + 1
  return memo(x, y, res%MOD)

ans = W*H
for x in range(1, W+1):
  for y in range(1, H+1): ans += func(x, y)

print(ans)