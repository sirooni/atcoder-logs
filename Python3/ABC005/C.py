T = int(input())
N = int(input())
A = [int(x) for x in input().split()]
M = int(input())
B = [int(x) for x in input().split()]

flg = True

if N < M:
  print("no")
else:
  arr = [0 for _ in range(101)]
  for t in A: arr[t] += 1

  for t in B:
    ok = False
    for x in range(T+1):
      if arr[t-T+x] > 0:
        if t-T+x < 0: continue
        arr[t-T+x] -= 1
        ok = True
      if ok: break
    if not ok: flg = False
    if not flg: break

  print("yes" if flg else "no")
