S = input()
L = len(S)

a = S[:(L-1)//2]
b = S[(L-1)//2+1:]

flg = S == S[::-1]
if flg: flg = a == a[::-1]
if flg: flg = b == b[::-1]

print("Yes" if flg else "No")
