K, N = map(int, input().split())
A = [int(x) for x in input().split()]

dis = []
for i in range(N):
  if i == 0: dis.append(K-A[-1]+A[0])
  else: dis.append(A[i]-A[i-1])

print(sum(dis) - max(dis))
