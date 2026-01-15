def power_func(a,n,p):
  bi=str(format(n,"b"))
  res=1
  for i in range(len(bi)):
    res=(res*res) %p
    if bi[i]=="1":
      res=(res*a) %p
  return res

m = 10**9 + 7

n, a, b = map(int, input().split())

s = power_func(2,n,m)

print(s)