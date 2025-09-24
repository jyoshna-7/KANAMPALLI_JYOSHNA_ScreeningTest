# Problem-3.py

a = int(input("Enter a: "))
if a % 2 == 0:  
    a = a - 1
num = 1
count = 0
while count < a:
    print(num, end=" ")
    num += 2
    count += 1
