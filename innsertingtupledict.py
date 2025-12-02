tuple=("raju","karthik","ranjith",2,34,4)
for  x in tuple:
    print(x)

tuple=("Narsaiah","Thirumala",13,34,5)
for x in range(len(tuple)-1,-1,-1):
    print(tuple[x])

tuple=("Narsaiah","Thirumala",13,34,5)
for  x in range(0,len(tuple)):
    print(tuple[x])

tuple=("Narsaiah","Thirumala",13,34,5)
for  x in range(0,2):
    print(tuple[x])

sets={"hi","welcome","hello"}
for  x  in range(0,2):
    print(sets)

dict={"bike_name":"pulsar","price":"one lakh","color":"red"}
for   x in dict:
    print(dict)


dict={"bike_name":"pulsar","price":"one lakh","color":"red"}
for   x in dict:
    print(dict[x])

dict={"bike_name":"pulsar","price":"one lakh","color":"red"}
for   x in dict:
     print(dict["price"])

ecommerce_data = [
    {
        "order_id": "ORD1001",
        "customer_name": "Amit Sharma",
        "product": "Wireless Mouse",
        "category": "Electronics",
        "quantity": 2,
        "price": 599.00,
        "status": "Delivered"
    },
    {
        "order_id": "ORD1002",
        "customer_name": "Neha Kapoor",
        "product": "Yoga Mat",
        "category": "Fitness",
        "quantity": 1,
        "price": 999.00,
        "status": "Shipped"
    },
    {
        "order_id": "ORD1003",
        "customer_name": "Rahul Mehta",
        "product": "Bluetooth Headphones",
        "category": "Electronics",
        "quantity": 1,
        "price": 1499.00,
        "status": "Pending"
    },
    {
        "order_id": "ORD1004",
        "customer_name": "Sneha Reddy",
        "product": "Cotton T-shirt",
        "category": "Fashion",
        "quantity": 3,
        "price": 399.00,
        "status": "Delivered"
    },
    {
        "order_id": "ORD1005",
        "customer_name": "Vikram Joshi",
        "product": "Notebook Set",
        "category": "Stationery",
        "quantity": 5,
        "price": 89.00,
        "status": "Cancelled"
    }
]
for x in  ecommerce_data:
    print(x["product"])

for x in  ecommerce_data: 
     if(x["status"]  == "Delivered"):
      print(x)


for x in ecommerce_data:
   if(x["price"]>250   and x["price"]<1000):
      print(x)


