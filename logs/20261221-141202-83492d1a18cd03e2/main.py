x = input().split()
sx = []
for i in x:
  if len(x[i]) < len(x[i+1]):
    sx.append(i)