class Dog:
    def __init__(self, name, breed, owner):
        self.name = name
        self.breed = breed
        self.owner = owner
    
    def bark(self):
        print("woof woof")
       
class Owner:
    def __init__(self, name, address, contact_number):
        self.name = name
        self.address = address
        self.phone_number = contact_number
    
owner1 = Owner("Danny", "1222 springfield","555-555-5555")
dog1 = Dog("Bruce", "Scottish Terrier", owner1)
dog1.bark()
print(dog1.owner.name)

print(dog1.name)
print(dog1.breed)

owner2 = Owner("Sally", "1222 springfield","555-555-5555")
dog2 = Dog("Freya", "Greyhound", owner2)
dog2.bark()
print(dog2.owner.name)
print(dog2.name)
print(dog2.breed)
