N, Q = map(int, input().split())
arr = [0] * (N+1)

for _ in range(Q):
  l, r = map(int, input().split())
  arr[l-1] += 1
  arr[r] -= 1

for i in range(N):
  arr[i] %= 2
  arr[i+1] += arr[i]

  print(arr[i], end="")
print()