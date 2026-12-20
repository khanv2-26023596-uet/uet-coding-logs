n = input().split()
k = int(input())
t = 0
for i in n:
  if len(i) == k:
    t += int(i)
print(t)