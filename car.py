class Car:
    def __init__(self, year_model,  make):
        self.__year_model =  year_model
        self.__make = make
        self.__speed = 0

    def set_year_model(self, year_model):
        self.__year_model = year_model

    def set_make(self, make):
        self.__make = make

    def set_speed(self, speed):
        self.__speed = speed

    def get_year_model(self):
        return self.__year_model

    def get_make(self):
        return self.__make

    def get_speed(self):
        return self.__speed

    def accelerate(self):
        self.__speed += 5

    def brake(self):
        self.__speed = max(0, self.__speed - 5)

    def __str__(self):
        return f'year_model: {self.__year_model}\n' + \
               f'make: {self.__make}\n' + \
               f'speed: {self.__speed}\n'



def main():
    my_car = Car('', '')

    year_model = input('Input year_model: ')
    my_car.set_year_model(year_model)

    make = input('Input make: ')
    my_car.set_make(make)

    speed = int(input('Input speed: '))
    my_car.set_speed(speed)

    for _ in range(5):
        my_car.accelerate()
        print(f'Speed is {my_car.get_speed()}')

    for _ in range(5):
        my_car.brake()
        print(f'Speed is {my_car.get_speed()}')


    print(my_car)


if __name__ == '__main__':
    main()

