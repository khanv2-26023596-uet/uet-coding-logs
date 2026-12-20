ds = list(map(int,input().split()))
d = {}
for x in ds:
  if x in d:
    d[x] += 1
  else:
    d[x] = 1
b = 0
for x in d:
  if(x+1) in d:
    dai = d[x] + d[x+1]
    if dai > b:
      b = dai
print(b)