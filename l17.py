sum=0
n=43217
for i in range(5):
    sum+=(n%10)
    n//=10
print(sum)
    
