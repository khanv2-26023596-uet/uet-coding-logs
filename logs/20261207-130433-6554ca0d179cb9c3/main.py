def is_perfect_number(x:int) -> bool:
  if x <= 0:
    return False
  n = 0
  for i in range(1,x):
    if x % i == 0:
      n += i
      if n == x:
        return True
  return False
x = int(input())
print(is_perfect_number(x))