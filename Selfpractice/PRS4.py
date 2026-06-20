class SmartLocker:
    def __init__(self, locker_id, owner_name, pin):
        self.locker_id = locker_id
        self.owner_name = owner_name
        self.__pin = pin
        self.__access_count = 0

    def verify_pin(self, entered_pin):
        return entered_pin == self.__pin

    def access_locker(self, entered_pin):
        if self.verify_pin(entered_pin):
            self.__access_count += 1
            print("Access Granted")
        else:
            print("Invalid PIN")

    def change_pin(self, old_pin, new_pin):
        if self.verify_pin(old_pin):
            self.__pin = new_pin
            print("PIN Changed Successfully")
        else:
            print("Incorrect Old PIN")

    def show_details(self):
        print(f"LockerID: {self.locker_id}")
        print(f"Owner: {self.owner_name}")
        print(f"AccessCount: {self.__access_count}")


locker_id, owner_name, pin = input().split()
locker = SmartLocker(locker_id, owner_name, pin)

q = int(input())

for _ in range(q):
    operation = input().split()

    if operation[0] == "ACCESS":
        locker.access_locker(operation[1])

    elif operation[0] == "CHANGE":
        locker.change_pin(operation[1], operation[2])

    elif operation[0] == "DETAILS":
        locker.show_details()
        
        
        
        
        
        '''
        101 Rahul 1234
5
ACCESS 1234
ACCESS 0000
CHANGE 1234 5678
ACCESS 5678
DETAILS

'''