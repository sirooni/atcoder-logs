arr = [ False for _ in range(12*24) ]

for _ in range(int(input())):
  a, b = input().split('-')
  A = int(a[0:2])*12 + int(a[2:4]) // 5
  B = int(b[0:2])*12 + int(b[2:4]) // 5 + (1 if int(b) % 5 != 0 else 0)
  for i in range(A, B): arr[i] = True

ans = ""
flg = False
for i in range(12*24):
  if arr[i] and not flg:
    flg = True
    ans += str(i//12).zfill(2) + str(i%12*5).zfill(2) + "-"
  if flg and (i == 12*24-1 or not arr[i+1]):
    flg = False
    ans += str((i+1)//12).zfill(2) + str((i+1)%12*5).zfill(2) + "\n"


print(ans, end="")
