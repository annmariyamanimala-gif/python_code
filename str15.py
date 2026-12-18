str="countvowels"
count=0
vowels="aeiou"
for i in str:
    if(i not in vowels):
        count+=1
print(count)