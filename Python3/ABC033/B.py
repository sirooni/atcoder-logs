N = int(input())
C = []

num = 0
for i in range(N):
  s, p = input().split()
  num += int(p)
  C.append([s, int(p)])

ans = "atcoder"
for i in range(N):
  if C[i][1] > num/2: ans = C[i][0]

print(ans)
