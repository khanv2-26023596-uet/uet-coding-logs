n = int(input())
dem = 0
for i in range(n):
  if i > 1 and n % i == 0:
    dem += 1
print(dem)
  
  
  
    