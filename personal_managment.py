import pickle
from employee import Employee



QUIT_CHOICE = 5
FILE_NAME = 'employee.pkl'
employee_dict = {}

def save_employee(some_dict):
    with open(FILE_NAME, 'wb') as file:
        pickle.dump(some_dict, file)


def get_employee():
    global employee_dict
    try:
        with open(FILE_NAME, 'rb') as file:
            employee_dict = pickle.load(file)
            print(f"✅ Loaded {len(employee_dict)} employees from file.")
    except FileNotFoundError:
        print(f"{FILE_NAME} not found! Creating default employees...")
        suzan = Employee('Suzan Meyers', '47899', 'accounting', 'vp')
        employee_dict[suzan.get_employee_ID()] = suzan
        mark = Employee('Mark Jones', '39119', 'IT', 'programmer')
        employee_dict[mark.get_employee_ID()] = mark
        joy = Employee('Joy Rogers', '81774', 'prod', 'engineer')
        employee_dict[joy.get_employee_ID()] = joy


def menu():
    print('1. Find employee\n' +
          '2. Add employee\n' +
          '3. Edit employee\n' +
          '4. Delete employee\n' +
          '5. Quit')


def main():
    get_employee()

    choice = 0
    while choice != QUIT_CHOICE:
        menu()
        choice = int(input('Выберите вариант: '))
        if choice == 1:
            employee_ID = input('Insert employee ID: ')
            employee = employee_dict.get(employee_ID)
            if employee:
                print(f'employee is {employee}')
            else:
                print("Employee is not exist!")
        elif choice == 2:
            name = input('Input name: ')
            employee_ID = input('Input ID: ')
            dept = input('Input dept: ')
            position = input('Input position: ')

            employee_dict[employee_ID] = Employee(name, employee_ID, dept, position)
            print(employee_dict)
        elif choice == 3:
            employee_ID = input('Insert employee ID: ')
            employee = employee_dict.get(employee_ID)
            if employee:
                employee.set_name(input('Input new name: '))
                employee.set_dept(input('Input new dept: '))
                employee.set_position(input('Input new position: '))
            else:
                print("Employee is not exist!")
        elif choice == 4:
            employee_ID = input('Insert employee ID: ')
            employee = employee_dict.get(employee_ID)
            if employee:
                del employee_dict[employee_ID]
            else:
                print("Employee is not exist!")
        elif choice == QUIT_CHOICE:
            print('Выходим из программы...')
        else:
            print('Ошибка: недопустимый выбор.')

    save_employee(employee_dict)


if __name__ == '__main__':
    main()