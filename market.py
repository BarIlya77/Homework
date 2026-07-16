from retailItem import RetailItem
from cashregister import CashRegister


def main():
    laptop = RetailItem('MacBook', 10, 1000)
    printer = RetailItem('Hewlett-Packard', 12, 400)
    mouse = RetailItem('MicroSoft', 58, 7)

    purchase_1 = CashRegister()
    purchase_1.purchase_item(laptop)
    purchase_1.purchase_item(printer)
    purchase_1.purchase_item(mouse)
    print('='*30 + '\n')
    print('Items: ')
    purchase_1.show_items()
    print('='*30 + '\n')
    print(f'Total price is ${purchase_1.get_total():.2f}\n\n')
    purchase_1.clear()

    product_1 = RetailItem('jacket', 12, 59.95)
    product_2 = RetailItem('jeans', 40, 34.95)
    product_3 = RetailItem('shirt', 20, 24.95)

    purchase_1.purchase_item(product_1)
    purchase_1.purchase_item(product_2)
    purchase_1.purchase_item(product_3)
    print('='*30 + '\n')
    print('Items: ')
    purchase_1.show_items()
    print('=' * 30 + '\n')
    print(f'Total price is ${purchase_1.get_total():.2f}')

if __name__ == '__main__':
    main()