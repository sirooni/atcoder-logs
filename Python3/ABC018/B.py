S = input()
for i in range(int(input())):
  l, r = map(int, input().split())
  S =  S[0:l-1] + S[l-1:r][::-1] + S[r:]
print(S)