def reverse(string):
    if len(string)==0:
        return string
    else:
        return reverse(string[1:]) + string[0]
a=str(input("enter a string: "))
print(reverse(a))