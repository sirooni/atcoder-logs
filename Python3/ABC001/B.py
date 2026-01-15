m = int(input()) / 1000
if m < 0.1:
  print("00")
elif m <= 5:
  print("{:0>2,.0f}".format(m*10))
elif m <= 30:
  print("{:0>2,.0f}".format(m+50))
elif m <= 70:
  print("{:0>2,.0f}".format((m-30)/5+80))
else:
  print("89")