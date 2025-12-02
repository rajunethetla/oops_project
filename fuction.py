# def add():  
#      a=10
#      b=14               //    user defined nnonn parameter
#      print(a+b)
# add()

# def add(a,b):
#     print(a+b)
# add(10,20)              // user deffined  parameter
# add(30,40)
# add(50,40)

# def add(*num):
#     print(sum(num))        //orbituary  function
# add(20,30,40,50)
# add(50,40,30,10)

# def details(*detail):
#     print(detail)                             //orbituary  function
# details("raju",22,"male","btech","Ece")


# def details(name,id):
#     print(name)
#     print(id)                                  //positionnnal funnction
# details("Raju",78)


# def details(name,id,age,gender,qualification):
#     print(name)
#     print(id)
#     print(age)
#     print(qualification)                                                   //keyword function
#     print(gender)
# details(name="raju",age=21,id=23,gender="male",qualification="btech")


# def details(hero,heroine,villain,sidecharacter):
#     print(f"hero:{hero},heroine:{heroine},villain:{villain},side character:{sidecharacter}")    //keyword function
# details(heroine="tamanna",hero="prabhas",villain="ranna",sidecharacter="katappa")


# def details(**detail):
#     print(detail)                                                                    // ** arbitary function
# details(name="raju",age=22,gender="male",qualification="btech",branch="Ece")  


# def sample():
#     print("hello")                             //return statement
#     return "hi"
# print(sample())


# def details(name,id):
#     return name,id                        //return statement
# print(details("raju",34))


# def billing(price,gst=0.18):
#     total_price=(price+gst*price)             //default parameter
#     return total_price                     
# print(billing(123))
# print(billing(190))
# print(billing(123,0.28))


# op=lambda:"hello"
# print(op)

# op=lambda:"hello"
# print(op())


# add=lambda x,y:x+y
# print(add(3,4))



def mul(num):
    for x in range(1,11):
        print(f"{num}x{x}={num*x}")
mul(6)
   








