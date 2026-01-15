def f(n):
  return n%4==1 if n%2 else n+(n%4==2)

a,b = map(int,input().split())
print( f(a-1) ^ f(b) )