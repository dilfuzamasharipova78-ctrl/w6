def log_operation(func):
    def wrapper(*args, **kwargs):
        result = func(*args, **kwargs)
        if result is True:
            print(f'[OK] {func.__name__} successful')
        elif result is False:
            print(f'[FAIL] {func.__name__} denied')
        return result  
    return wrapper
class Equipment:
    _inventory = []
    def __init__(self, name, total_units):
        self.name = name
        self.total_units = total_units
        self._rented = 0
        Equipment._inventory.append(self)
    @log_operation
    def rent(self):
        if self._rented >= self.total_units:
            return False
        self._rented += 1
        return True
    @log_operation
    def return_item(self):
        if self._rented <= 0:
            return False
        self._rented -= 1
        return True
    def available(self):
        return self.total_units - self._rented
    def rental_rate(self):
        if self.total_units == 0:
            return 0.0
        rate = (self._rented / self.total_units) * 100
        return float(round(rate, 1))
    @classmethod
    def from_sheet(cls, entry):
        name, units = entry.split(":")
        return cls(name, int(units))
    @staticmethod
    def is_valid_serial(serial):
        return len(serial) == 13 and serial.isdigit()

    @classmethod
    def total_available(cls):
        return sum(item.available() for item in cls._inventory)
e1 = Equipment("Projector", 2)
e2 = Equipment.from_sheet("Camera:3")

e1.rent()
e1.rent()
e1.rent()
e1.return_item()

e2.rent()
e2.return_item()
e2.return_item()

print(f"{e1.name}: available = {e1.available()}, rental = {e1.rental_rate()}%")
print(f"{e2.name}: available = {e2.available()}, rental = {e2.rental_rate()}%")

print(f"Valid serial '1234567890123': {Equipment.is_valid_serial('1234567890123')}")
print(f"Valid serial '123-456': {Equipment.is_valid_serial('123-456')}")
print(f"Total available in shop: {Equipment.total_available()}")