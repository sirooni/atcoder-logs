import sys
sys.setrecursionlimit(10**9)

S = input()
arr = ["dream", "dreamer", "erase", "eraser"]

def func(T):
  if len(T) > len(S): return False
  if T != S[:len(T)]: return False

  res = T == S
  if not res:
    for t in arr: res |= func(T+t)
  return res

print("YES" if func("") else "NO")