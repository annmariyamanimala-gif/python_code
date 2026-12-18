str="Hello  world"
count=0
for i in str:
    if i.isspace():
        count+=1
print(count)


v='helo world'
print(v.replace(" ",""))