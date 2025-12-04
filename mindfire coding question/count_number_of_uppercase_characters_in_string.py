string=input("enter a string: ")
count=0
for i in string:
    if(i.isupper()):
     count=count+1
print("the number of uppercase characters is: ")
print(count)