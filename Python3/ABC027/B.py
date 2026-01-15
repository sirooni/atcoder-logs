N = int(input())
A = [int(x) for x in input().split()]
num = sum(A)/N

if num%1 > 0: print(-1)
else:
  ans = 0
  for i in range(N-1):
    A[i+1] += A[i] - num
    if A[i] != num: ans += 1
  print(ans)
