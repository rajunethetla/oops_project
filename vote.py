num=int(input("enter value:"))
if num>=18:
    print("eligible to  vote")
else:
    print("not eligible to vote")




ch = input("Enter a character: ")
ch = ch.lower()
if ch == 'a' or ch == 'e' or ch == 'i' or ch == 'o' or ch == 'u':
    print("It is a vowel.")
else:
    print("It is not a vowel.")




a=int(input("enter a value:"))
b=int(input("enter b value:"))
temp=a
a=b
b=temp
print(f"after swapping: a={a},b={b}")






num=int(input("enter year:"))
if num%4==0 and num%100!=0 or num%400==0:
    print("leap year")
else:
    print("not a leap year")

