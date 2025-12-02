x=1
while(x<=20):
    print(x)

x=1
while(x<=20):
    print(x)
    x+=1

x=1
while(x<=20):
    if x%2==0:
        print(x)                
    x+=1

num=5678
num1=str(num)                               
for x in range(len(num1)-1,-1,-1):
    print(num1[x])

num=345
print(num%10)        

num=7895
while(num>0):
    ld=num%10          
    print(ld)
    num=num//10
print(num)
    
islogin=True
day=1
while(islogin and day<=30):
    print(f"watchingnetflix-{day}")
    day+=1
print("subcription expired")

num=767
rev=0
num1=num
while(num>0):
    ld=num%10
    rev=rev*10+ld
    num=num//10
    print(rev)
if(num1==rev):
    print("palindrome")
else:
    print("not palindrome")


num=767                                    
sum=0
while(num>0):
    ld=num%10         
    sum+=ld
    num=num//10
print(sum)

num=7896
count=0
while(num>0):
    ld=num%10
    count+=1          
    num=num//10
print(count)

num=678
sum=0
while(num>0):
    ld=num%10
    sum+=ld**2
    num=num//10
print(sum)

num=153
num1=num
num2=num
count=0
while(num>0):
    ld=num%10
    count+=1
    num=num//10
    print(count)
sum=0
while(num1>0):
    ld=num%10
    sum+=ld**count
    num1=num1//10
print(sum)
if(sum==num2):
    print("armstrong number")
else:
    print("not a armstrong number")


num = int(input("enter num:"))
num1 = []
for i in range(1,num+1):
     if(num%i == 0):              
         num1+=[i]
         print(num1)

num = int(input("enter num:"))
i = 1
while(i <= num):
     if(num%i == 0):
         print(i,end=" ")
     i+=1



    



       
     





