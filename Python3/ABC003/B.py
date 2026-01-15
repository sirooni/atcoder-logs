S = input()
T = input()

arr = ['a', 't', 'c', 'o', 'd', 'e', 'r']

flg = True
for i in range(len(S)):
  s = S[i]
  t = T[i]
  flg = s == t or (s == '@' and t in arr) or (t == '@' and s in arr)

  if not flg: break

print("You can win" if flg else "You will lose")