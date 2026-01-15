N, K = map(int, input().split())
arr = [int(x) for x in input().split()]

arr.sort(reverse=True)

ans = 0
for i in range(K-1, -1, -1):
  ans = (ans + arr[i]) / 2

print(ans)