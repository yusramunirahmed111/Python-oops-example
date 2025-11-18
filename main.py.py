# main.py

from abc import ABC, abstractmethod

# --- 1. Encapsulation (Hiding complexity/Protecting data) ---
class BankAccount:
    """Demonstrates Encapsulation."""
    def __init__(self, initial_balance):
        # __balance is a "private-like" attribute (name-mangled)
        self.__balance = initial_balance 
        
    def deposit(self, amount):
        """Allows access to modify the internal state."""
        if amount > 0:
            self.__balance += amount
            print(f"💰 Deposited ${amount}. New balance: ${self.__balance}")
        else:
            print("❌ Deposit amount must be positive.")

    def get_balance(self):
        """Allows controlled access to the internal state."""
        return self.__balance

# --- 2. Abstraction (Hiding implementation details) ---
class Vehicle(ABC):
    """Demonstrates Abstraction using an Abstract Base Class (ABC)."""
    @abstractmethod
    def start_engine(self):
        """An abstract method that MUST be implemented by subclasses."""
        pass

    def drive(self):
        """A concrete method with a visible implementation."""
        print("🛣️ Vehicle is moving forward.")

class Car(Vehicle):
    """Concrete implementation of the abstract Vehicle."""
    def start_engine(self):
        # Implementation details are hidden from the outside
        print("🔑 Car engine started with ignition sequence.") 

# --- 3. Inheritance (Code Reusability) ---
class Animal: 
    """Parent/Base Class for Inheritance."""
    def __init__(self, name):
        self.name = name

    def eat(self):
        print(f"🍖 {self.name} is eating.")

class Dog(Animal): 
    """Child/Derived Class demonstrating Inheritance."""
    def __init__(self, name, breed):
        # Calls the parent class constructor
        super().__init__(name) 
        self.breed = breed

    def bark(self):
        print(f"🐶 {self.name} the {self.breed} barks: Woof!")

# --- 4. Polymorphism (Many Forms) ---
class Cat(Animal):
    """Another Child Class used for Polymorphism/Method Overriding."""
    def __init__(self, name):
        super().__init__(name)
        
    # Overriding the parent's eat method (Polymorphism)
    def eat(self):
        print(f"🐟 {self.name} is delicately nibbling food.")

    def make_sound(self):
        print("Meeoow.")

class Duck: 
    """A non-inherited class demonstrating Duck Typing Polymorphism."""
    def make_sound(self):
        print("Quack!")

# --- Execution Block ---
if __name__ == "__main__":
    print("================================")
    print("--- 1. ENCAPSULATION Example ---")
    print("================================")
    account = BankAccount(initial_balance=100)
    account.deposit(50)
    # Accessing the balance through a controlled method (getter)
    print(f"Current Balance (Controlled): ${account.get_balance()}")
    # Attempting to access the 'private' variable directly is discouraged
    # print(account.__balance) # This would fail

    print("\n================================")
    print("--- 2. ABSTRACTION Example ---")
    print("================================")
    my_car = Car()
    my_car.drive()      # Calls the implemented (concrete) method
    my_car.start_engine() # Calls the abstract method implementation

    print("\n================================")
    print("--- 3. INHERITANCE Example ---")
    print("================================")
    my_dog = Dog("Buddy", "Golden Retriever")
    # Inherited method
    my_dog.eat()
    # Dog's specific method
    my_dog.bark()

    print("\n================================")
    print("--- 4. POLYMORPHISM Example ---")
    print("================================")
    # --- A. Method Overriding ---
    my_cat = Cat("Whiskers")
    # This calls the Cat's overridden eat() method, not the Animal's
    my_cat.eat() 

    # --- B. Duck Typing ---
    duck = Duck()
    
    pets = [my_cat, duck]

    # The same method call (make_sound) works differently on different objects
    for pet in pets:
        pet.make_sound()