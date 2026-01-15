N = int(input())
B = [ int(x) for x in input().split() ]

ans = B[0]
for i in range(N-1):
  if i < N-2: ans += min(B[i], B[i+1])
  else: ans += B[i]

print(ans)