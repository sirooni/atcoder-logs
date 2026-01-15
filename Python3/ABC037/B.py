N, Q = map(int, input().split())

arr = [0] * N
for _ in range(Q):
  L, R, T = map(int, input().split())
  for i in range(L, R+1): arr[i-1] = T

print("\n".join([str(x) for x in arr]))