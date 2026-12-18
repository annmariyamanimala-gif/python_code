str="hello123 world"
count=0
for i in str:
    if i.isdigit():
        count+=1
print(count)