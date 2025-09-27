class Pet:
    def __init__(self, name, species, breed, age, description, pet_id=None):
        self.name = name
        self.species = species
        self.breed = breed
        self.age = age
        self.description = description
        self.pet_id = pet_id

    def __str__(self):
        return f"{self.name} ({self.species}, {self.breed}), Age: {self.age}, ID: {self.pet_id}"

class Adopter:
    def __init__(self, name, address, phone, email, adopter_id=None):
        self.name = name
        self.address = address
        self.phone = phone
        self.email = email
        self.adopter_id = adopter_id

    def __str__(self):
        return f"{self.name}, Address: {self.address}, ID: {self.adopter_id}"

class AdoptionApplication:
    def __init__(self, pet, adopter, application_date, application_id=None):
        self.pet = pet
        self.adopter = adopter
        self.application_date = application_date
        self.application_id = application_id
        self.status = "Pending"

    def approve(self):
        self.status = "Approved"

    def reject(self):
        self.status = "Rejected"

    def __str__(self):
        return f"Application ID: {self.application_id}, Pet: {self.pet.name}, Adopter: {self.adopter.name}, Status: {self.status}"

class PetShelter:
    def __init__(self):
        self.pets = []
        self.adopters = []
        self.applications = []
        self.next_pet_id = 1
        self.next_adopter_id = 1
        self.next_application_id = 1

    def add_pet(self, pet):
        pet.pet_id = self.next_pet_id
        self.pets.append(pet)
        self.next_pet_id += 1

    def add_adopter(self, adopter):
        adopter.adopter_id = self.next_adopter_id
        self.adopters.append(adopter)
        self.next_adopter_id += 1

    def submit_application(self, pet, adopter, application_date):
        application = AdoptionApplication(pet, adopter, application_date)
        application.application_id = self.next_application_id
        self.applications.append(application)
        self.next_application_id += 1
        return application

    def find_pet_by_id(self, pet_id):
        for pet in self.pets:
            if pet.pet_id == pet_id:
                return pet
        return None

    def find_adopter_by_id(self, adopter_id):
        for adopter in self.adopters:
            if adopter.adopter_id == adopter_id:
                return adopter
        return None

    def list_pets(self):
        for pet in self.pets:
            print(pet)

    def list_adopters(self):
        for adopter in self.adopters:
            print(adopter)

    def list_applications(self):
        for application in self.applications:
            print(application)

from datetime import date

# Example Usage
shelter = PetShelter()

# Create some pets
pet1 = Pet("Buddy", "Dog", "Golden Retriever", 3, "Friendly and playful")
pet2 = Pet("Whiskers", "Cat", "Siamese", 5, "Calm and affectionate")

# Add pets to the shelter
shelter.add_pet(pet1)
shelter.add_pet(pet2)

# Create some adopters
adopter1 = Adopter("Alice Smith", "123 Main St", "555-1234", "alice@example.com")
adopter2 = Adopter("Bob Johnson", "456 Oak Ave", "555-5678", "bob@example.com")

# Add adopters to the shelter
shelter.add_adopter(adopter1)
shelter.add_adopter(adopter2)

# Submit adoption applications
application1 = shelter.submit_application(pet1, adopter1, date(2024, 1, 15))
application2 = shelter.submit_application(pet2, adopter2, date(2024, 1, 20))

# Approve an application
application1.approve()

# List pets, adopters, and applications
print("Pets:")
shelter.list_pets()
print("\nAdopters:")
shelter.list_adopters()
print("\nApplications:")
shelter.list_applications()

# Find a pet and an adopter by ID
found_pet = shelter.find_pet_by_id(1)
found_adopter = shelter.find_adopter_by_id(2)

if found_pet:
    print(f"\nFound Pet: {found_pet}")
if found_adopter:
    print(f"Found Adopter: {found_adopter}")