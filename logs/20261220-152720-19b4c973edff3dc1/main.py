import ast
nums = ast.literal_eval(input())
dem = []
for i in range(len(nums)):
  lan = 0
  for x in range(i+1,len(nums)):
    if nums[x] < nums[i]:
      lan += 1
  dem.append(lan)
print(dem)