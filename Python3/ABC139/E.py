N = int(input())
A = [ [ int(a)-1 for a in input().split() ] for _ in range(N) ]

ans = 0
flg = True
checked = []
while sum(len(v) for v in A) > 0:
  for i in range(N):
    if i in checked: continue
    if len(A[i]) == 0: continue
    index = A[i][0]
    if index in checked: continue
    if len(A[index]) == 0:
      flg = True
      break
    if A[index][0] == i:
      flg = False
      checked.append(i)
      checked.append(A[i][0])
      A[i].pop(0)
      A[index].pop(0)
  if flg:
    ans = -1
    break
  ans += 1
  flg = True
  checked = []

print(ans)
