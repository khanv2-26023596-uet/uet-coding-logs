import ast

ds =ast.literal_eval(input())
new = []
for i in ds:
  if type(i) == list:
    for x in i: 
      new.append(x)
  else:
    new.append(i)
print(new)