N,M = map(int,input().split())
l = []
d = [ [] for _ in range(N) ]

def f(d,v,c):
  for q in c:
    if q in v:
      v.remove(q)
      v = f(d,v,d[q])
  return v

for i in range(M):
  s = list(map(int,input().split()))
  d[s[0]-1].append(s[1]-1)
  d[s[1]-1].append(s[0]-1)
  l.append(s)

for i in range(M):
  a,b = l[i]
  d[a-1].remove(b-1)
  d[b-1].remove(a-1)

  ans = 0
  c = [ [ j for j in range(N)] for _ in range(N) ]
  for i in range(N):
    p = [ j for j in range(N) ]
    for j in range(i):
      if j in d[i]:
        for k in c[j]:
          if k in p: p.remove(k)
          
    p = f(d,p,d[i])
    for q in p:
      c[i].remove(q)
    for j in range(0,i+1):
      if j in p: p.remove(j)
    ans += len(p)
  print(ans)
