a,b,k = map(int,input().split())
n = 0

for i in range(100,0,-1):
  if a%i == 0 and b%i == 0:
    n += 1
    if n == k:
      print(i)
      break
