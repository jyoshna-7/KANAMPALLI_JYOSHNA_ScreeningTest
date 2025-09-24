# Problem-2.py
# Print first a odd numbers (1, 3, 5, ...)

a = int(input("Enter a: "))
num = 1   
count = 0 

while count < a:
    print(num, end=" ")
    num += 2   
    count += 1
