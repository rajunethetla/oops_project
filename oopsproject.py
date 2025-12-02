# class Product:
#     def __init__(self, id, name, price):
#         self.id = id
#         self.name = name
#         self.price = price

# class Store:
#     def __init__(self):
#         self.products = [
#             Product(1, "iPhone", 12000),
#             Product(2, "Samsung", 30000),
#             Product(3, "Laptop", 60000),
#             Product(4, "Smart Watch", 4000)
#         ]
#         self.cart = []

#     def view_products(self):
#         print("Available Products:")
#         for product in self.products:
#             print(f"{product.id}. {product.name} - ₹{product.price}")

#     def add_product(self):
#         product_id = int(input("Enter a product id to add: "))
#         for product in self.products:
#             if product.id == product_id:
#                 self.cart.append(product)
#                 print("Item added to cart successfully!")
#                 return
#         print("Item not found.")

#     def view_cart(self):
#         if not self.cart:
#             print("Cart is empty.")
#             return
#         total = 0
#         print("Your Cart:")
#         for product in self.cart:
#             print(f"{product.id}. {product.name} - ₹{product.price}")
#             total += product.price
#         print("Total cost:", total)

#     def remove_product(self):
#         product_id = int(input("Enter a product id to remove: "))
#         for product in self.cart:
#             if product.id == product_id:
#                 self.cart.remove(product)
#                 print("Product removed successfully!")
#                 return
#         print("Item not found in cart.")

#     def checkout(self):
#         if not self.cart:
#             print("Cart is empty. Add products before checkout.")
#             return
#         print("Your order is placed. Thank you for shopping!")


# s = Store()
# s.view_products()
# s.add_product()
# s.view_cart()
# s.add_product()
# s.view_cart()
# s.remove_product()
# s.checkout()




class bankAccount:
    def __init__(self,name,balance):
        self.name=name
        self.__balance=balance
    def withdrawl(self,amount):
        if(amount>self.__balance):
            print("insufficient balance")
        else:
            self.__balance=self.__balance-amount
            print("withdrawl successful")
    def check_balance(self):
        print("your currennt bbalance is:",self.__balance)
    def deposit(self,amount):
        self.__balance+=amount
        print("deposit successful")

b=bankAccount("raju",1000)
b.withdrawl(200)
b.check_balance()
b.withdrawl(100)
b.check_balance()
b.deposit(2000)
b.check_balance()
b.withdrawl(10000)
b.check_balance()
b.deposit(7300)
b.withdrawl(10000)
