N = int(input())
A = [ int(x)-1 for x in input().split() ]
B = [ int(x) for x in input().split() ]
C = [ int(x) for x in input().split() ]

ans = B[A[0]]
for i in range(1,N):
  ans += B[A[i]]
  if A[i] == A[i-1]+1:
    ans += C[A[i-1]]

print(ans)