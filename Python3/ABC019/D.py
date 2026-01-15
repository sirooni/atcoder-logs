N = int(input())

dia = 0
num = [1, 1]

for t in range(2):
  for i in range(1, N+1):
    if num[t] == i: continue
    print("?", num[t], i)
    d = int(input())
    if d > dia:
      dia = d
      num[t^1] = i

print("!", dia)
