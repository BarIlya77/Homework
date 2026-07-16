from employee import Employee

class ProductionWorker(Employee):
    def __init__(self, name, employee_ID, dept, position, shift_number, wage_rate):
        self.__shift_number = shift_number
        self.__wage_rate = wage_rate
        Employee.__init__(self, name, employee_ID, dept, position)

    def set_shift_number(self, shift_number):
        self.__shift_number = shift_number

    def set_wage_rater(self, wage_rate):
            self.__wage_rate = wage_rate

    def get_shift_number(self):
        return self.__shift_number

    def get_wage_rater(self):
            return self.__wage_rate

    def __str__(self):
        return f'name: {self.get_name()}\n' + \
               f'employee_ID: {self.get_employee_ID()}\n' + \
               f'dept: {self.get_dept()}\n' + \
               f'position: {self.get_position()}\n' + \
               f'shift_number: {self.__shift_number}\n' + \
               f'wage_rate: {self.__wage_rate}\n'


def menu():
    print('1. Find employee\n' +
          '2. Add employee\n' +
          '3. Edit employee\n' +
          '4. Delete employee\n' +
          '5. Quit')


def main():
    name = input('Input name: ')
    employee_ID = input('Input ID: ')
    dept = input('Input dept: ')
    position = input('Input position: ')
    shift_number = input('Input shift_number: ')
    wage_rate = input('Input wage_rate: ')
    employee = ProductionWorker(name, employee_ID, dept, position, shift_number, wage_rate)
    print(employee)
    # print(employee.get_shift_number)
    # print(employee.get_wage_rater)

    # employee_1 = ProductionWorker('Ilya', '12345', 'IT',
    #                               'Best Programmer', 1, 1000)


if __name__ == '__main__':
    main()
