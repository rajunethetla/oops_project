x=[1,2,3,4,5,6]
print(x)
print(len(x))
print(x[3])
print(x[-2])

x=["hi","hello","welcome","some",2,3]
print(x[2])
print(x[-3])
print(x[2][5])
x[2]="home"
x[4]=x[4]+2
print(len(x))
print(x)

x=[1,2,"hello","welcome",5,6]
print(len(x))
print(x[2][0])

x=[1,2,"hello","welcome",5,6]
print(f"length of {x[2]} is {len(x[2])}")
print(f"length of {x[-3]} is {len(x[-3])}")


x=["hi","welcome","java","python","html"]
x[2]="javascript"
x[4]="css"
print(x)


x=[22,10,23,34,56,78]
x[2]=x[2]+4
op=x+[5]
print(x)
print(op)