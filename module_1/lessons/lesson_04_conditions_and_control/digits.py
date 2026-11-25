import sys

if len(sys.argv) !=2:
    print("Використання: python digits.py <ціле число>")
elif not sys.argv[1].isdigit():
    print("Використання: python digits.py <ціле число>")
else:
    total=0
    number= int(sys.argv[1])
    while number>0:
        total=total+number%10
        number //= 10
    print("Сума цифр:",total)


