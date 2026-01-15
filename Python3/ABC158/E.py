N, P = map(int, input().split())
S = input()

t = 1
ans = 0
for i in range(1,N+1):
  if int(S[-1:-(i+1):-1]) % P == 0:
    ans += t
    t += 1

print(ans)