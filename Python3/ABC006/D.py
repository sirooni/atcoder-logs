N = int(input())
m = 0
ans = 0
for i in range(N):
  t = int(input())
  if t >= m: m = t
  else: ans += 1  

print(ans)