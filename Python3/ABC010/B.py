N = int(input())
ans = 0

for n in [int(x) for x in input().split()]:
  while n%2 == 0 or n%3 == 2:
    ans += 1
    n -= 1

print(ans)