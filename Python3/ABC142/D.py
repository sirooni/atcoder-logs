A, B = map(int,input().split())
A,B = max(A,B), min(A,B)

while A%B != 0:
  tmp = B
  B = A % B
  A = tmp

i = 2
ans = 1
while B > 1:
  if B%i == 0:
    ans += 1
    while B%i == 0:
      B //= i
  i += 1

print(ans)