import math

xa, ya, xb, yb, T, V = map(int, input().split())
N = int(input())
A = [ [int(x) for x in input().split()] for _ in range(N)]

def func(a, b, c, d):
  return math.sqrt((a-c)**2 + (b-d)**2)

flg = False
G = T * V
for x,y in A:
  if func(xa, ya, x, y) + func(x, y, xb, yb) <= G: flg = True
  if flg: break

print("YES" if flg else "NO")
