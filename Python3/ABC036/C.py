N = int(input())
a = [int(input()) for _ in range(N)]
b = sorted(a[:])
c = {}

num = b[0]
np = 0
for p in b:
  if not p in c:
    c[p] = np
    np += 1

for p in a: print(c[p])
