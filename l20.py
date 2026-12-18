n=int(input("Enter the number:"))
smallest=n%10
while(n>0):
    if(smallest>n%10):
        smallest=n%10
    n//=10
print(smallest)