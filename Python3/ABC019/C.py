N = int(input())

A = sorted([int(x) for x in input().split()])[::-1]
B = [False] * N

dic = {}
for i,x in enumerate(A):
  if x in dic: dic[x].append(i)
  else: dic[x] = [i]

def func(x):
  if x%2 == 1: return
  if x//2 in dic:
    for i in dic[x//2]: B[i] = True
  func(x//2)

ans = 0
for i in range(N):
  if B[i]: continue
  for j in dic[A[i]]: B[j] = True
  ans += 1
  func(A[i])


print(ans)
