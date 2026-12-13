chuoi = input().split()
k = int(input())
d = {}
for i in range(0,len(chuoi),2):
  key = chuoi[i]
  val = int(chuoi[i+1])
  d[key] = val
moi = {}
for key in d:
  if d[key] > k:
    moi[key] = d[key]
print(moi)