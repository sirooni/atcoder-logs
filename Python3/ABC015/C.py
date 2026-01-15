N, K = map(int, input().split())

A = [ [int(x) for x in input().split()] for _ in range(N) ]

def func(x, i):
  if i == N: return x == 0
  for j in range(K):
    if func(x^A[i][j], i+1): return True
  return False

print("Found" if func(0, 0) else "Nothing")
