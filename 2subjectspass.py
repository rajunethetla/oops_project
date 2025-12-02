# maths=int(input("enter maths marks:"))
# physics=int(input("enter physics marks:"))
# chemistry=int(input("enter chemistry marks:"))
# count=0
# if maths>=35:
#     count += 1
# if physics>=35:
#     count += 1
# if chemistry>=35:
#     count += 1
# if count>=2:
#     print("pass")
# else:
#     print("fail")


maths=int(input("enter maths marks:"))
physics=int(input("enter physics marks:"))
chemistry=int(input("enter chemistry marks:"))
if(maths>35 and physics>35)  or (physics>35 and chemistry>35) or (chemistry>35 and  maths>35):
    print("pass")
else:
    print("fail")



withdrawl=int(input("enter amount withdrwal:"))
balance=int(input("enter balance  amount:"))
if  withdrawl > balance:
   print("insufficient balance")
if withdrawl <= balance:
   print("sufficient balance")
if withdrawl %  100 == 0:
   print("withdraw successfful")
else:
   print("withdrawl should be multiple of 100")





# balance=5000
# withdrawl=int(input("enter withdraw amounnt"))
# if balance<0:
#    print("negative bbalannce")
# elif withdrawl>balance:
#    print("insufficient balance")
# else:
#    balance-=withdrawl
#    print("withdrawal successful")
#    print("remaining balance:,balance")
    