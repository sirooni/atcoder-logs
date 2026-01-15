N = int(input())
H = [int(h) for h in input().split()]

ans = 0
buf = 0
left = 0
for h in H:
  if left >= h:
    left = h
    buf += 1
    if buf >= ans: ans = buf
  else:
    left = h
    buf = 0

print(ans)