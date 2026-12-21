# TODO: Chia hết từng thừa số nguyên tố, cập nhật thừa số lớn nhất.
# TODO: Kiểm tra phần còn lại sau vòng lặp và in đáp án.
n = int(input())
uoc = 0
if n >= 2:
  for i in range(2,n+1):
    if n % i == 0:
      uoc = i
    for j in range(int(i)):
      if j > i:
        uoc = j
    