arr = [ i+1 for i in range(6) ]

def swap5(t):
  res = [ 0 for _ in range(6) ]
  for i in range(6): res[i-t] = arr[i]
  return res

def swap1(t):
  res = [ 0 for _ in range(6) ]
  for i in range(6):
    if i < t: res[i] = arr[i+1]
    elif i == t: res[i] = arr[0]
    else: res[i] = arr[i]
  return res


N = int(input()) % 30
arr = swap5(N//5)
arr = swap1(N%5)

print("".join([str(x) for x in arr]))
