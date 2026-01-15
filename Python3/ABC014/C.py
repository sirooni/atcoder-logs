L = 1000001

n = int(input())
arr = [0 for _ in range(L)]

for _ in range(n):
  a, b = map(int, input().split())
  arr[a] += 1
  if b < L-1: arr[b+1] -= 1

for i in range(1, L): arr[i] += arr[i-1]

print(max(arr))
