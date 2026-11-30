#coffe shop cup
class Coffee_shop:
    def __init__(self,drink_name,size):
        self.drink_name=drink_name
        self.size=size
    def describe(self):
        return self.drink_name,self.size
c1 = Coffee_shop("Large","Latte")
print(c1.describe())     

#libray book
class book:
    def __init__(self,title,author):
        self.title=title
        self.author=author
        self.is_checked_out=False
    def checkout(self):
        self.is_checked_out=True
        print("book checked out")
    def return_book(self):
        self.is_checked_out=False
        print("book returned")
b1=book("python","john")
print(b1.is_checked_out)
b1.checkout()
print(b1.is_checked_out)
b1.return_book()
print(b1.is_checked_out)  

#pet feeder
class petFeeder:
    def __init__(self,pet_name):
        self.pet_name=pet_name
        self.meals_fed=0
    def feed(self):
        self.meals_fed +=1
        return self.meals_fed
p1=petFeeder("Tommy")

print(p1.feed())
print(p1.feed())
print(p1.feed()) 

#smart thermostart
class Thermostat:
    def __init__(self,room_name,temperature):
        self.room_name=room_name
        self.temperature=temperature
    def raise_temp(self,amount):
        self.temperature+=amount
    def lower_temp(self,amount):
        self.temperature-=amount
t1=Thermostat("bedroom",20)
t1.raise_temp(5)
print(t1.temperature)
t1.lower_temp(3)
print(t1.temperature)

#shoopingcart
class shoppingcart:
    def __init__(self):
        self.items=[]
    def add_item(self,name):
        self.items.append(name)
    def item_count(self):
        return len(self.items)
cart=shoppingcart()
cart.add_item("laptop")
cart.add_item("mobile")
cart.add_item("mouse")
print(cart.items)
print(cart.item_count())            

        