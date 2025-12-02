# list1=["hello","hi","python","react","javascript"]
# op=[]
# for  i  in list1:
#     print(len(i))
#     op.append(len(i))
# print(op)
# op=[len(i)  for  i in list1]
# print(op)


# list1=[2,4,5,6,7,8]
# op=[i*3 for i in list1]
# print(op)


# op=[i  for i  in range(5,11)]
# print(op)


# op=[i**2  for  i  in  range(2,10)]
# print(op)


# list1=["hi","hello","subbmit"]
# op=[str.upper() for str in list1]
# print(op)


# list1=["LIST","list","TUPLE","tuple"]
# def  caseconversion(x):
#     if x==x.upper():
#         k=x.lower()
#         return  k
#     else:
#         k=x.upper()
#         return k
# op=[caseconversion(str) for str  in  list1]
# print(op)



# list1=["python","java","javascript","react"]
# def rev(x):
#     revr=""
#     for i in range(len(x)-1,-1,-1):
#         revr+=x[i]
#     return  revr
# op3=[rev(x)  for  x  in  list1]
# print(op3)
# op4=[rev(x)  for  x  in list1   if(len(x))>4]
# print(op4)



# list1=[12,13,14,15,16,17,18]
# op=[i-3 for i  in list1  if i%2==0]
# print(op)



# def prime(num):
#     num=12
#     isprime=True
#     for  i in range(2,num):
#        if num%i==0:
#             isprime=False
#             break
#     if(isprime):
#         print("number is  prime")
#         return  True
#     else:
#         print("number is not a prime")
#         return False
# op=[x for x  in range(2,51)  if(prime(x))]
# print(op)




# str="something"
# op=tuple(x  for x in str)
# print(op)



# op=tuple((x,x**2) for x in range(2,10))
# print(op)



# str="tupleconversion"
# op=tuple(x for x in str if x in "aeiouAEIOU")
# print(op)



# str="tupleconversion"
# op=set(x for  x in  str  if x  in "aeiouAEIOU")
# print(op)


# str1="something"
# op1={'x':x  for x in  str1}
# print(op1)


# dic={"a":"one","a":"two"}
# print(dic)



# list1=["js","pythonn","react"]
# op={x:list1[x]  for x in range(len(list1))}
# print(op)


# dict={"stu1":"kiran","stu2":"nanndhini","stu3":"raju"}
# op={x:dict[x]+"-10000coders"  for x in dict}
# print(op)


# list1=["tuple","list","pythonn"]
# for  x in list1:
#     print(x)
#     for  y in x:
#         print(y)



list1=["tuple","list","pythonn"]
for x in list1:
    rev=""
    for y  in range(len(x)-1,-1,-1):
        rev+=x[y]
    print(rev)

























