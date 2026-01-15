dic = {}
for _ in range(int(input())):
  s = input()
  if s in dic: dic[s] += 1
  else: dic[s] = 1

ans = ""
MAX = 0
for k, v in dic.items():
  if v > MAX:
    ans = k
    MAX = v

print(ans)
