class Employee:
    def __init__(self, name,  employee_ID, dept, position):
        self.__name =  name
        self.__employee_ID = employee_ID
        self.__dept = dept
        self.__position = position

    def set_name(self, name):
        self.__name = name

    def set_employee_ID(self, employee_ID):
        self.__employee_ID = employee_ID

    def set_dept(self, dept):
        self.__dept = dept

    def set_position(self, position):
        self.__position = position

    def get_name(self):
        return self.__name

    def get_employee_ID(self):
        return self.__employee_ID

    def get_dept(self):
        return self.__dept

    def get_position(self):
        return self.__position

    def __str__(self):
        return f'name: {self.__name}\n' + \
               f'employee_ID: {self.__employee_ID}\n' + \
               f'dept: {self.__dept}\n' + \
               f'position: {self.__position}\n'



def main():
    employee_list = []
    suzan = Employee('Suzan Meyers', '47899', 'accounting', 'vp')
    employee_list.append(suzan)
    mark = Employee('Mark Jouns', '39119', 'IT', 'programmer')
    employee_list.append(mark)
    joy = Employee('Joy Rojers', '81774', 'prod', 'engineer')
    employee_list.append(joy)
    
    print('\n' + '='*30 + '\n')
    for employee in employee_list:
        print(employee)


if __name__ == '__main__':
    main()
