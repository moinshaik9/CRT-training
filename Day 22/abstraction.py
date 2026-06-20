'''  A - Abstraction Definition
Hiding implementation details, exposing only essential features. Shows "what" not "how."

B - Benefits
Simplifies complex systems
Reduces code duplication
Improves maintainability
Enables code reuse
Facilitates team collaboration
C - Core Principle
Separate interface (what users see) from implementation (how it works internally).

D - Data Abstraction
Hide internal data structures. Expose through controlled methods (getters/setters).

       class BankAccount:
    def __init__(self):
        self.__balance = 0  # Hidden
    
    def deposit(self, amount):  # Interface
        self.__balance += amount
        
        E - Encapsulation (Related)
Bundles data + methods together. Works with abstraction to hide internals.

F - Functions as Abstraction
Functions abstract away complex logic into simple calls.

#result = calculate_total(items)  # Don't need to know internal logic

G - Generalization
Create general templates (classes, interfaces) applicable to many situations.

H - Hierarchies
Abstraction enables inheritance hierarchies:

Vehicle (abstract)
├── Car
├── Bike
└── Truck

I - Interfaces
Define contracts. Classes implement them without showing how

class PaymentProcessor:  # Interface
    def process_payment(self): pass
    
    
    
    


''' 
from abc import ABC, abstractmethod

# Abstract Class
class Payment(ABC):

    def __init__(self, amount):
        self.amount = amount

    @abstractmethod
    def pay(self):
        pass

    @abstractmethod
    def get_payment_type(self):
        pass


# Child Class 1
class CreditCardPayment(Payment):

    def pay(self):
        print(f"₹{self.amount} paid using Credit Card")

    def get_payment_type(self):
        return "Credit Card"


# Child Class 2
class UpiPayment(Payment):

    def pay(self):
        print(f"₹{self.amount} paid using UPI")

    def get_payment_type(self):
        return "UPI"

# Main Program
payments = [
    CreditCardPayment(5000),
    UpiPayment(1500),
 
]

for payment in payments:
    print("Payment Type:", payment.get_payment_type())
    payment.pay()
    print("-" * 30)
    