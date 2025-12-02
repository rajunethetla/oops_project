# def sample():
#     x=25
#     print(x)
# sample()                 //local scope

# def  sample1():
#     print(x)
# sample1()



# x=25
# def sample():
#     print(x)
# sample()         //globbal scope
                          
# def sample1():
#     print(x)
# sample1()



# def func1():
#     def func2():
#         x=25
#         print(x)         // enclosed scope
#     func2()

# func1()


# def sample():
#     global x
#     x=25
# sample()                //local to global
# print(x)

# def sample1():
#     print(x)
# sample1()



# def sample1():
#     x=10
#     def sample2():
#         nonlocal x
#         x=5                     //enclosed to nonlocal
#         print(x)
#     sample2()
# sample1()




# x='H'
# ascii_value=ord(x)
# if('A'<x<'Z'):
#     print("it is uppercase")
#     convrt=ascii_value+32          //ascii values to convrt from uppercase to lowercase
#     print(chr(convrt))                 and lowercase to uppercase
# elif('a'<x<'z'):
#     print("it is lowercase")
#     convrt=ascii_value-32
#     print(chr(convrt))
# else:
#     print("invalid character")




x='c'
ascii_value=ord(x)
if('A'<x<'Z'):
    print("it is uppercase")
    convrt=ascii_value+34
    print(chr(convrt),"converted to lowercase")
elif('a'<x<'z'):
    print("it is lowercase")
    convrt=ascii_value-31
    print(chr(convrt),"converted to uppercase")
else:
    print("invalid character")

