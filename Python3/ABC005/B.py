N = int(input())
ans = int(input())
for _ in range(N-1):
  t = int(input())
  ans = min(ans, t)

print(ans)