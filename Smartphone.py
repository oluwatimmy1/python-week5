# Create a class representing anything you like a Smartphone
# Add attributes and methods to bring the class to life!
class Smartphone:
    def __init__(self, brand, model, password): # constructors to initialize each object  unique values.
        self.brand = brand   # public attribute
        self.model = model
        self._password = password  # private attribute

# Getter for password
    def get_password(self):
        return "Access Denied! (private)"
    
    def set_password(self, new_password):
        self._password = new_password

    def get_specs(self):
        return f"Brand: {self.brand}, Model: {self.model}, password: {self._password}"

# Add an inheritance layer to explore polymorphism or encapsulation.
class AndroidPhone(Smartphone):
    def __init__(self, brand, model, password, android_version):
        super().__init__(brand, model, password, )
        self.android_version = android_version

    def get_specs(self):
        return f"spec.{self.brand}, Android Version: {self.android_version}"

# Create objects
samsung = AndroidPhone("Samsung", "Galaxy S24", "1234", "Android 14")
tecno = AndroidPhone("Tecno", "Camon 30", "5678", "Android 13")

for phone in [samsung, tecno]:
    print(phone.get_specs())
