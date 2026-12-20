n , t = map(int,input().split())
days = [0,31,29,31,30,31,30,31,31,30,31,30,31]
if t < 1 or t > 12:
  print('invalid')
elif n < 1 or n > days[t]:
  print('invalid')
else:
 ngay = 0
 for i in range(1,t):
   ngay += days[i]
 ngay += n
 print(ngay)