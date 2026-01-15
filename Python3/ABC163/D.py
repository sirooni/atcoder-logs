N, K = map(int, input().split())

MOD = 10**9 + 7
def f(t):
  return (N-t+1)*t+1

ans = 0
for i in range(K, N+2):
  ans += f(i)
  ans %= MOD
print(ans)