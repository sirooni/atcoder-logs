N = int(input())
S = input()

def f(i):
  if i == 0: return "b"
  if i%3 == 0: return "b" + f(i-1) + "b"
  if i%3 == 1: return "a" + f(i-1) + "c"
  if i%3 == 2: return "c" + f(i-1) + "a"


print((N-1)//2 if S == f((N-1)//2) else "-1")
