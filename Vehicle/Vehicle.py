class Vehicle:
    def __init__(self, maxspeed, mileage):
        self.maxspeed = maxspeed
        self.mileage = mileage

audi = Vehicle(240,18)
honda = Vehicle(120,16)
print("Audi Max Speed:",audi.maxspeed)
print("Audi Mileage:",audi.mileage)
print("Honda Max Speed:",honda.maxspeed)
print("Honda Mileage:",honda.mileage)
