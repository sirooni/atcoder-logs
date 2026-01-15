a = {}

for s in [input() for _ in range(int(input()))]:
  if s in a: a[s] += 1
  else: a[s] = 1

a = sorted(a.items(), key=lambda x:x[1], reverse=True)
n = a[0][1]
i = 1
while i < len(a) and a[i][1] == n: i += 1
a = a[:i]
a = sorted(a, key=lambda x:x[0])

for s,t in a:
  print(s)