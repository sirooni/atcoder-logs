N, X = map(int, input().split())

ans = 0
for i, v in enumerate([int(x) for x in input().split()]):
  if 1<<i & X > 0: ans += v

print(ans)
