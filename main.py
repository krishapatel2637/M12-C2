number = int(input("Enter the number:"))
def firstsetbit(number):
    count = 1
    while(number>0):
        if(number & 1 == 1):
            break
        count = count + 1
        number>>=1
    return count
position = firstsetbit(number)
print(position)