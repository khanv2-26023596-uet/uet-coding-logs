# TODO: Chia hết từng thừa số nguyên tố, cập nhật thừa số lớn nhất.
# TODO: Kiểm tra phần còn lại sau vòng lặp và in đáp án.
n = int(input())
uoc = 0
for i in range(n):
    if n % i == 0:
     uoc = i
     uocnt = True
    for j in range(2,int(uoc)**2+1):
      if uoc % j == 0:
        uocnt = False
        break
    if uocnt:
      uocnt = j
print(uocnt)
        
    
    