class Phone:
    def __init__(self):
        self.contacts = {}

    def add_contact(self, name, number):
        self.contacts[name] = number
        print(f"Contact '{name}' added successfully.")

    def remove_contact(self, name):
        if name in self.contacts:
            del self.contacts[name]
            print(f"Contact '{name}' removed successfully.")
        else:
            print(f"Contact '{name}' not found.")

    def make_call(self, name):
        if name in self.contacts:
            print(f"Calling {name} ({self.contacts[name]})...")
        else:
            print(f"{name} is not in your contacts.")


class Camera:
    def take_pic(self):
        print("The picture was taken successfully.")


class Smartphone(Phone, Camera):
    def __init__(self):
        Phone.__init__(self)  


sp = Smartphone()

sp.add_contact("Alice", "123456789")
sp.add_contact("Bob", "987654321")
sp.make_call("Alice")
sp.make_call("Charlie")  
sp.remove_contact("Bob")

sp.take_pic()
