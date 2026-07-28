odd = None
even = None
while True:
    num = int(input("Enter a number: "))
    if num == 0:
        break
    if num % 2 == 0:
        if even is None or even < num:
            even = num
    if num % 2 == 1:
        if odd is None or odd < num:
            odd = num
print(odd, even)
