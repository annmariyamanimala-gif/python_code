num = int(input("Enter the number: "))
original = num
reversedNum = 0
while num != 0:
    remainder = num % 10
    reversedNum = reversedNum * 10 + remainder
    num = num // 10
if original == reversedNum:
    print("Palindrome")
else:
    print("Not Palindrome")