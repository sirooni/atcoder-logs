A = int(input())
B = int(input())
ans = int(input())

while ans%A != 0 or ans%B != 0: ans += 1
print(ans)