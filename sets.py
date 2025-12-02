# set_of_number={1,2,3,4,5,2,3,4,5}
# set1={"hi","js","css","python"}
# set1.add(4)
# set1.remove("css")
# set2=set1+{"i",4}
# print(set1[2])
# print(set1)
# print(set_of_number)





# a=int(input("enter a value:"))
# b=int(input("enter a value:"))
# if(a<b):
#     print(f"smallest number is {a}")
# else:
#     print(f"smallest number is {b}")


bike_info={"bike_name":"pulsar","cost":95000,
           "colors":["red","black","blue"],
           "model":["ns-150","ns-200","220f","150-dts"]}
print(bike_info)
bike_info["ABS"]=True
bike_info["cost"]=100000
print(bike_info)
print(bike_info["colors"])
print(bike_info["colors"][1])

stud_info={}
stud_info["name"]="raju"
stud_info["gender"]="male"
stud_info["age"]=22
stud_info["skills"]=["html","css","js","python","react","sql"]
stud_info["highest qualification"]="btech"
stud_info["name"]="N.Raju"
stud_info["skills"]=stud_info["skills"]+["node js"]
del stud_info["gender"]
print(stud_info)