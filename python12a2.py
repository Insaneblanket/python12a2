class computer:
    def __init__(self):
        self.__max_price = 50000

    def sell(self):
        print(f"Selling Price: {self.__max_price}")

    def set_max_price(self,price):
        self.__max_price = price

c = computer()

c.sell()


c.__max_price = 70000
c.sell()


c.set_max_price(90000)
c.sell()