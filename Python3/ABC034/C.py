W, H = map(int, input().split())

MOD = 1000000007

def modinv(a):
  b, u, v = MOD, 1, 0
  while b > 0:
    t = a // b
    a -= t * b
    a, b = b, a
    u -= t * v
    u, v = v, u
  u %= MOD
  if u < 0: u += MOD
  return u

factrial = [1] * (W+H-1)
for i in range(1, W+H-1): factrial[i] = (factrial[i-1]*i) % MOD

ans = factrial[W+H-2]
ans *= modinv(factrial[W-1])
ans %= MOD
ans *= modinv(factrial[H-1])
ans %= MOD
print(ans)
