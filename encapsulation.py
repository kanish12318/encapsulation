class computer:
    def __init__(self):
        self.__max_price=7000
    def sell(self):
        print("selling price:{}".format(self.__max_price))
    def setmaxprice(self,price):
        self.__max_price=price
c=computer()
c.sell()
c.setmaxprice(1000)
print("attempting to change price directly")
c.sell()
print("attempting to change price after setter mathod")
c.setmaxprice(1000)
c.sell()