class Car:
    def __init__(self, brand, model):
        self.brand = brand
        self.model = model
    def get_brand(self):
        return self.brand + " !"
        
    def full_name(self):
        return f"{self.brand} {self.model}"
    def full_type(self):
        return "Petrol or Diessel"
class ElectricCar(Car):
    def __init__(self, brand, model, battery_size):
        super().__init__(brand,model)
        self.battery_size = battery_size
    def full_type(self):
        return "Electric charge"




my_tesla= ElectricCar("Tesla", "model S", "85KWh")
print(my_tesla.full_type())
my_new_car = Car("Tata", "Safari")
print(my_new_car.full_type())

# my_tesla= ElectricCar("Tesla", "model S", "85KWh")
# print(my_tesla.full_name())


# my_car=Car("Toyota", "Corolla")
# print(my_car.brand)
# print(my_car.modle)



# my_new_car = Car("Tata", "Safari")
# print(my_new_car.modle)
