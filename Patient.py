class Patient:
    def __init__(self, name, address, phone, emergency_contact):
        self.__name = name
        self.__address = address
        self.__phone = phone
        self.__emergency_contact = emergency_contact

    def set_name(self, name):
        self.__name = name

    def set_address(self, address):
        self.__address = address

    def set_phone(self, phone):
        self.__phone = phone

    def set_emergency_contact(self, emergency_contact):
        self.__emergency_contact = emergency_contact

    def get_name(self):
        return self.__name

    def get_address(self):
        return self.__address

    def get_phone(self):
        return self.__phone

    def get_emergency_contact(self):
        return self.__emergency_contact

    def __str__(self):
        return f'name: {self.__name}\n' + \
            f'address: {self.__address}\n' + \
            f'phone: {self.__phone}\n' + \
            f'emergency_contact: {self.__emergency_contact}\n'


class Procedure:
    def __init__(self, name,  date, doctor_name, cost):
        self.__name =  name
        self.__date = date
        self.__doctor_name = doctor_name
        self.__cost = cost

    def set_name(self, name):
        self.__name = name

    def set_date(self, date):
        self.__date = date

    def set_doctor_name(self, doctor_name):
        self.__doctor_name = doctor_name

    def set_cost(self, cost):
        self.__cost = cost

    def get_name(self):
        return self.__name

    def get_date(self):
        return self.__date

    def get_doctor_name(self):
        return self.__doctor_name

    def get_cost(self):
        return self.__cost


    def __str__(self):
        return f'name: {self.__name}\n' + \
               f'date: {self.__date}\n' + \
               f'doctor_name: {self.__doctor_name}\n' + \
               f'cost: ${self.__cost}\n'


def main():
    patient_list = []
    bob = Patient('Bob Jouns', 'Perm, Kim, 55-99, 614002', '+795622313213', 'Jon, +746546161651')

    procedure_list = [
        Procedure('medical examination', 'today', 'Irvin', 250),
        Procedure('X-ray', 'today', 'Jemison', 500),
        Procedure('blood test', 'today', 'Smit', 200),
        ]

    print('\n' + '=' * 30 + '\n')
    print(bob)
    total_cost = 0
    for procedure in procedure_list:
        print(procedure)
        total_cost += procedure.get_cost()
    print(f'total cost is ${total_cost}')


if __name__ == '__main__':
    main()
