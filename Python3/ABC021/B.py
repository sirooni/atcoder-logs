N = int(input())
a, b = map(int, input().split())
K = int(input())
arr = [True if i == a or i == b else False for i in range(N+1)]

flg = True

for i in list(map(int, input().split())):
  if arr[i]: flg = False
  else: arr[i] = True

print("YES" if flg else "NO")
