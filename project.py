products = [
    {"id": 1, "name": "Laptop", "price": 80000},
    {"id": 2, "name": "iPhone", "price": 50000},
    {"id": 3, "name": "Mobile", "price": 20000},
    {"id": 4, "name": "Tablet", "price": 25000},
    {"id": 5, "name": "Headphones", "price": 3000},
    {"id": 6, "name": "Smartwatch", "price": 7000},
    {"id": 7, "name": "Keyboard", "price": 1500},
    {"id": 8, "name": "Mouse", "price": 800},
    {"id": 9, "name": "Monitor", "price": 12000},
    {"id": 10, "name": "Printer", "price": 6000},
]
cart=[]
def viewproducts():
    print("view products is excueted")
    for i in products:
        print(f"the product id is {i['id']} and name is {i['name']} which costs {i['price']}")
def viewcart():
    for item in cart:
        print(item)
def addtocart():
    product_id = int(input("Enter the product ID to add to cart: "))
    quantity = int(input("Enter quantity: "))
    
    for product in products:
        if product["id"] == product_id:
            for item in cart:
                if item["id"] == product_id:
                    item["quantity"] += quantity
                    print(f"Updated quantity for {product['name']} to {item['quantity']}.")
                    return
            cart.append({"id": product["id"], "name": product["name"], "price": product["price"], "quantity": quantity})
            print(f"Added {quantity} x {product['name']} to cart.")
            return

    print("Product not found.")
    print("add to cart is excueted")
def updatecart(cart):    
    id=int(input("Enter the ID"))
    for item in cart:
        if item['id']==id:
            item['quantity']+=1
            print(" Item Quantity Updated sucessfully")
            break
    else:
            print("Product Not Found")
def removefromcart():
    print("remove from cart is excueted")
def checkout():
    print("checkout is excueted")

def menu():
    ip=int(input("enter choice :"))
    if ip ==1:
        viewcart()
    elif ip==2:
        addtocart()
    elif ip==3:
        viewproducts()
    elif ip==4:
        updatecart(cart)
    elif ip==5:
        removefromcart()
    elif ip==6:
        checkout()
    else:
        print('invalid option')
menu()