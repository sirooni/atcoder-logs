N, M = map(int, input().split())

arr = [0] * (M+1)
ans = 0

for i in range(N):
  l, r, s = map(int, input().split())
  arr[l-1] += s
  arr[r] -= s
  ans += s

for i in range(1, M+1): arr[i] += arr[i-1]
ans -= min(arr[0:-1])

print(ans)

