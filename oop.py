class vehicle:
    def __init__(self,brand,cost):
        self.brand=brand
        self.cost=cost
    
    def display(self):
        print(f"{self.brand} car brand is displayed")

    def display1(self):
        print(f"{self.cost} cost of a car")

op=vehicle("benz",150000)
op.display()
op.display1()
    