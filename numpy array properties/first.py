
#WAP TO PRIME NUMBER

num = int(input("Enter a number: "))
num2= False
if num == 1:
    print( num, "is not a prime number")
elif num > 1:
    for i in range(2, num):
        if (num % i) == 0:
            num2 = True
            break
    #check if flag is true
    if num2:
        print(num, "is a prime number")
    else:
        print(num, "is not a prime number")

    