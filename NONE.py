i = 0
sum = None
while i != -999:
    i = float(input("Enter a number: "))
    if i == -999:
        break
    if sum is None:
        sum = i
    else:
        sum += i
print(sum)