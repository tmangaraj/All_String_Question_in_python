def remove(string , n):
    first= string[:n]
    last=string[n+1: ]
    return first+last
string=input("Enter a string: ")
n=int(input("enter to remove the nth index charcter from non-empty string: "))
print(remove(string,n))