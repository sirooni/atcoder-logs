N = int(input())
A = [int(x) for x in input().split()]

dic = {}

for v in A:
  if v in dic: dic[v] += 1
  else: dic[v] = 1

P = 0
for v in dic.values():
  P += v*(v-1)//2

for x in A: print(P-dic[x]+1)
