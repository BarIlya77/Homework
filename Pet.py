class Pet:
    def __init__(self, name,  animal_type, age):
        self.__name =  name
        self.__animal_type = animal_type
        self.__age = age

    def set_name(self, name):
        self.__name = name

    def set_animal_type(self, animal_type):
        self.__animal_type = animal_type

    def set_age(self, age):
        self.__age = age

    def get_name(self):
        return self.__name

    def get_animal_type(self):
        return self.__animal_type

    def get_age(self):
        return self.__age

    def __str__(self):
        return f'name: {self.__name}\n' + \
               f'animal_type: {self.__animal_type}\n' + \
               f'age: {self.__age}\n'



def main():
    my_pet = Pet('', '', 0)

    name = input('Input name: ')
    my_pet.set_name(name)

    animal_type = input('Input animal_type: ')
    my_pet.set_animal_type(animal_type)

    age = int(input('Input age: '))
    my_pet.set_age(age)


    print(my_pet)


if __name__ == '__main__':
    main()

