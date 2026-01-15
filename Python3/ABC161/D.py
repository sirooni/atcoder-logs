import queue
q = queue.Queue()
for i in range(1, 10): q.put(i)

K = int(input())
t = 0
ans = 0

while t < K:
  t += 1
  ans = q.get()
  p = int(str(ans)[-1])
  for i in range(-1, 2):
    if 0 <= p+i < 10: q.put(int(str(ans) + str(p+i)))

print(ans)
