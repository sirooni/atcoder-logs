N = int(input())
A = [ int(x)-1 for x in input().split() ]
B = [ 0 for _ in range(N) ]

for i,t in enumerate(A):
  B[t] = i+1

print(" ".join([str(x) for x in B]))