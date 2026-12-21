def hamming_distance(x: int, y: int) -> int:
    if x == y:
      return 0
    else:
      return bin(x^y).count('1')
  

x, y = map(int, input().split())
print(hamming_distance(x, y))