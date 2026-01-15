N, G, E = map(int, input().split())
p = [int(x) for x in input().split()]
rel = [ [] for _ in range(N) ]

for _ in range(E):
  a,b = map(int, input().split())
  rel[a].append(b)
  rel[b].append(a)

for i in p:
  print(i, rel[i])