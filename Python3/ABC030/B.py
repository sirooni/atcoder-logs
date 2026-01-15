n, m = map(int, input().split())
a = m/60 * 360
b = n%12/12 * 360 + a*30/360
print(min(abs(a-b), 360-abs(a-b)))