import random

N, b1, b2, b3 = map(int, input().split())
A = [ [-1 for i in range(N)] for j in range(N) ]
B = sorted([ b1, b2, b3 ])


l = [ [int(c) for c in input().split()] for _ in range(N) ]
r = [ [int(c) for c in input().split()] for _ in range(N) ]


def f(total, n, i, y, x):
  while n-total < l[y][x]:
    if x == i:
      return r[y][x], total, i
    total -= A[y][i]
    i += 1
  if l[y][x] <= n-total and n-total <= r[y][x]:
    return n-total, total, i
  else:
    return -1, total, i


for y in range(N):
  for x in range(N):
    if x == 0:
      A[y][x] = r[y][x]
      continue

    total = sum(A[y][0:x])
    i = 0

    A[y][x], total, i = f(total, B[2], i, y, x)
    if A[y][x] == -1:
      A[y][x], total, i = f(total, B[1], i, y, x)
    if A[y][x] == -1:
      A[y][x], total, i = f(total, B[0], i, y, x)
    if A[y][x] == -1:
      A[y][x] = r[y][x]



for i in range(N):
  print(" ".join( [str(n) for n in A[i]] ))
