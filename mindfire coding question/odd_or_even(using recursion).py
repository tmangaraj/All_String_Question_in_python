def check(n):
    if(n<2):
        return(n%2==0)
    return(check(n-2))
n=(int(input("enter a number")))
if (check(n)==True):
    print("enter a number is even number")
else:
    print("number is a odd number")