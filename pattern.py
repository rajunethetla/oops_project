# n=5
# for i in range(1,n+1):
#     print("*"*i)

# n=5
# for i in range(n,0,-1):
#     print("*"*i)

# n=5
# for i in range(1,n+1):
#     print(" "*(n-i)+"*"*(2*i-1))

# n=5
# for i in range(n,0,-1):
#     print(" "*(n-i)+"*"*(2*i-1))

# n=5
# for i in range(1,n+1):
#     print(" "*(n-i)+"*"*(2*i-1))
# for i in range(n-1,0,-1):
#     print(" "*(n-i)+"*"*(2*i-1))

# n=5
# for i in range(1,n+1):
#     print("*"*n)

n=5
for row in range(1,n+1):
    rows=0
    for col in range(1,row+1):
        rows=rows*10+col
    print(rows)

n=5
for row in range(1,n+1):
    rows=0
    for col in range(1,row+1):
        rows=rows*10+row
    print(rows)

n=5
for row in range(1,n+1):
    rows=""
    for col in range(1,row+1):
        rows+=chr(97+col-1)
    print(rows)

n=5
for row in range(1,n+1):
    rows="" 
    for col in range(1,row+1):
        rows+=chr(97+row-1)
    print(rows)

a="Raju"
op=""
for i in a:
    op+=i
    print(op)



# n=5
# for x in range(n,0,-1):
#     op=0
#     for y in range(5,x+1):
#         op+=x*10+y
#     print(op)



# list=["hello","some","dawath"]
# dict={}
# for char in list:
#     if char in dict:
#         dict[char]+=1
#     else:
#         dict[char]=1
# print(dict)
