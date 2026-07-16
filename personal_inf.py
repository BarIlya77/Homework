class Personal:
    def __init__(self, name,  address, age, phone_number):
        self.__name =  name
        self.__address = address
        self.__age = age
        self.__phone_number = phone_number

    def set_name(self, name):
        self.__name = name

    def set_address(self, address):
        self.__address = address

    def set_age(self, age):
        self.__age = age

    def set_phone_number(self, phone_number):
        self.__phone_number = phone_number

    def get_name(self):
        return self.__name

    def get_address(self):
        return self.__address

    def get_age(self):
        return self.__age

    def get_phone_number(self):
        return self.__phone_number


    def __str__(self):
        return f'name: {self.__name}\n' + \
               f'address: {self.__address}\n' + \
               f'age: {self.__age}\n' + \
               f'phone_number: {self.__phone_number}\n'



def main():
    person_list = []
    for i in range(3):
        print(f'\n---- Person {i+1}:---')
        name = input('Input name: ')
        address = input('Input address: ')
        age = int(input('Input age: '))
        phone_number = input('Input phone_number: ')

        person = Personal(name, address, age, phone_number)
        person_list.append(person)

    print('\n' + '='*30 + '\n')
    for _ in person_list:
        print(_)



if __name__ == '__main__':
    main()
