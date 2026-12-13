n = list(map(int,input().split()))
for i in range(len(n)):
  if n[i] > n[i-1]:
    print('Tang')
   if n[i] < n[i-1]:
    print('Giam')
   else:
    print('Vo danh')