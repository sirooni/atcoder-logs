a = 0
b = 0
c = []
ans = 10000000
N = int(input())
for i in input().split():
  a += int(i)
  c.append(int(i))

for i in range(N):
  b += c[i]
  ans = min(abs(a/2-b)*2, ans)

print(int(ans))