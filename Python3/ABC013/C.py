N, H = map(int, input().split())
A, B, C, D, E = map(int, input().split())

ans = 1 << 30

for X in range(N):
  Y = ((N-X)*E - H - B*X) / (D+E)
  Y = int(Y+1)
  if Y < 0: break
  ans = min(X*A + Y*C, ans)

print(ans)
