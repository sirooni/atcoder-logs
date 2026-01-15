S = [input() for _ in range(3)]

dic = {"a": 0, "b": 1, "c": 2}
arr = ["A", "B", "C"]

old = "a"
while True:
  i = dic[old]
  if len(S[i]) == 0:
    print(arr[i])
    break
  old = S[i][0]
  S[i] = S[i][1:]
