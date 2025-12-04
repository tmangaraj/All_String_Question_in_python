lower=(int(input("enter a lower number: ")))
upper=(int(input("enter a upper number: ")))

for i in range(lower,upper+1):
    if(i%7==0 and i%5==0):
        print(i)