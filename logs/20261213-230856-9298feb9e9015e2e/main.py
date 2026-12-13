n = input(). split()
dem = {}
for i in n:
  if i in dem:
   dem[i] += 1
  else:
   dem[i] = 1
print(dem)