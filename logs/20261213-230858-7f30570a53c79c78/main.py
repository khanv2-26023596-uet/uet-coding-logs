n = list(map(int,input().split()))
s = list(map(int,input().split()))
giao = []
for i in n:
  if i in s and i not in giao:
    giao.append(i)
print(giao)   
    