string=input("enter a string: ")
count=0
for i in string:
    if(i.islower()):
        count=count+1
print("the number of lowercase characters is: ")
print(count)