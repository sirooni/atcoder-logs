ans = 0
for _ in range(3):
  a, b = map(int, input().split())
  ans += a//10*b

print(ans)