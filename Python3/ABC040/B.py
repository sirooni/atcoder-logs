N = int(input())

INF = 1 << 30
ans = INF
for i in range(1, int(N**(1/2))+2):
  j = int(N/i)
  ans = min(abs(i-j)+(N-i*j), ans)

print(ans)