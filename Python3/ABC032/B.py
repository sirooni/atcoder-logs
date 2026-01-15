S = input()
N = int(input())
L = len(S)

dic = {}
ans = 0

for i in range(L-N+1):
  s = S[i:i+N]
  if not s in dic:
    ans += 1
    dic[s] = True

print(ans)