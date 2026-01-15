key = "WBWBWWBWBWBW"

arr = ["Do", "Re", "Mi", "Fa", "So", "La", "Si"]
S = input()

for i in range(7):
  if S[:len(key)] == key: print(arr[i])
  p = key[1:].index("W") + 1
  key = key[p:] + key[:p]
