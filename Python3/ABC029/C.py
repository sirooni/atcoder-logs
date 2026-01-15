N = int(input())
arr = ["a", "b", "c"]

def f(s):
  if len(s) == N:
    print(s)
  else:
    for c in arr: f(s+c)

f("") 