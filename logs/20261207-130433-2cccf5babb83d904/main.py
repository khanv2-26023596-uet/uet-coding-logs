def sum_of_digits(n: int) -> int:
 t = 0
 while n > 0:
   t += n % 10
   n //= 10
 return t
n = int(input())
print(sum_of_digits(n))