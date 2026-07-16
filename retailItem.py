class RetailItem:
    def __init__(self, description, stock, price):
        self.__description = description
        self.__stock = stock
        self.__price = price

    def set_description(self, description):
        self.__description = description

    def set_stock(self, stock):
        self.__stock = stock

    def set_price(self, price):
        self.__price = price

    def get_description(self):
        return self.__description

    def get_stock(self):
        return self.__stock

    def get_price(self):
        return self.__price

    def __str__(self):
        return f'description: {self.__description}\n' + \
            f'stock: {self.__stock}\n' + \
            f'price: ${self.__price}\n'


def main():
    product_list = []
    product_1 = RetailItem('jacket', 12, 59.95)
    product_list.append(product_1)
    product_2 = RetailItem('jeans', 40, 34.95)
    product_list.append(product_2)
    product_3 = RetailItem('shirt', 20, 24.95)
    product_list.append(product_3)

    print('\n' + '=' * 30 + '\n')
    for product in product_list:
        print(product)

if __name__ == '__main__':
    main()
