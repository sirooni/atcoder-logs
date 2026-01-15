N = int(input())

MAX = 0
MAX2 = 0

for _ in range(N):
  P = int(input())
  if P > MAX:
    MAX2 = MAX
    MAX = P
  elif P > MAX2 and P != MAX:
    MAX2 = P

print(MAX2)