count_3=0
count_5=0
for i in range(1,100):
    if(i%3==0):
        count_3+=1
    elif(i%5==0):
        count_5+=1
print(count_3 , count_5)