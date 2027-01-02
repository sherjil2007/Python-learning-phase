class car:
    name = "bmw"
    model = "x5"
    year = 2020
    color = "black"
    condition = "new"
    type = "automatic"
    class_type = "sedan"
    tyre = "alloy"
    use = "personal"
    uasage = "daily"

my_car = car()
print(my_car.name)
print(my_car.model)
print(my_car.year)
print(my_car.color)
print(my_car.condition)
print(my_car.type)
print(my_car.class_type)
print(my_car.tyre)
print(my_car.use)
print(my_car.uasage)
my_car2 = car() # creating another object of car class.
my_car2.name = "audi"   # we can change the value of name attribute of my_car2 object.
print(my_car2.name)