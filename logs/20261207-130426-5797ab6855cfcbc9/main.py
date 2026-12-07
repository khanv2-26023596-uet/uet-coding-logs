a, b = map(int, input().split())
def Max_Of_Two(a, b) -> int:
 if a >= b:
  return a
 else:
  return b
print(Max_Of_Two(a, b))