N = int(input())
A = [int(x) for x in [input() for _ in range(N)]]

arr = [ 1 for _ in range(N) ]
ans = 0

for i in range(N):
  for j in range(N):
    if i == j: continue
    if A[i] % A[j] == 0: arr[i] += 1
  if arr[i] % 2 == 0:
    ans += 1/2
  else:
    ans += (arr[i]+1)/(2*arr[i])

print(ans)
