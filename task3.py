class Vehicle:
    def __init__(self, brand, model, year):
        self.brand = brand
        self.model = model
        self.year = year

    def display_basic_info(self):
        print(f"Vehicle : {self.year} {self.brand} {self.model}")

    def start_engine(self):
        print(f"The {self.brand} {self.model}'s engine is starting...")

class Car(Vehicle):
    def __init__(self, brand, model, year, fuel_type):
        
        super().__init__(brand, model, year)
        self.fuel_type = fuel_type

    def display_car_details(self):
        self.display_basic_info()
        print(f"Fuel    : {self.fuel_type}")

my_car = Car("Tata", "Nexon EV", 2026, "Electric")
my_car.display_car_details()
my_car.start_engine()
