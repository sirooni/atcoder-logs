dic = {}
N = int(input())
for _ in range(N):
  p = input()
  if p in dic: dic[p] += 1
  else: dic[p] = 0

print(sum(dic.values()))
