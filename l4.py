even_count=0
odd_count=0
for i in range(101):
    if(i%2!=0):
        odd_count+=1
    else:
        even_count+=1
print(even_count , odd_count)