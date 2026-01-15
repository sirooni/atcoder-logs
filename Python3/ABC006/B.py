a = [ 0 for _ in range(10**6)]
a[2] = 1
for i in range(3, 10**6):
  a[i] = a[i-3] + a[i-2] + a[i-1]
  a[i] %= 10007

print(a[int(input())-1])