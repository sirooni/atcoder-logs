N = int(input())
P = [ int(x) for x in input().split() ]

ans = 0
for i in range(1,N):
  ans += i**2

print(ans)