N = int(input())

dic = {}
ans = 0

for _ in range(N):
  S = input()
  if not S in dic:
    ans += 1
    dic[S] = True

print(ans)