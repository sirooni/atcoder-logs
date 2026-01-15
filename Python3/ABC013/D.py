N, M, D = map(int, input().split())
A = [int(x)-1 for x in input().split()]

class UniTree:
  def __init__(self, i):
    self.i = i
    self.goal = i
    self.n = 1

  def swap_goal(self, i):
    tmp = self.goal
    self.goal = arr[i].goal
    arr[i].goal = tmp

  def setN(self):
    if self.n != 1: return
    i = self.goal
    path = []
    while i != self.i:
      i = arr[i].goal
      path.append(i)
      self.n += 1
    for j in path:
      arr[j].n = self.n

  def calcGoal(self, t):
    t %= self.n
    res = self.i
    for _ in range(t): res = arr[res].goal
    return res

arr = [UniTree(i) for i in range(N)]

for i in A[::-1]:
  arr[i].swap_goal(i+1)

for u in arr: u.setN()
for u in arr: print(u.calcGoal(D) + 1)
