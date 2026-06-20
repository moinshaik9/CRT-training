class InvalidLoginError(Exception):
    pass


class LoginSystem:
    def __init__(self, username, password):
        self.username = username
        self.password = password

    def login(self, entered_username, entered_password):
        if (entered_username == self.username and
                entered_password == self.password):
            print("Login Successful")
        else:
            raise InvalidLoginError("Invalid Username or Password")


try:
    # Stored credentials
    system = LoginSystem("moin", "1234")

    # User input
    username = input("Enter Username: ")
    password = input("Enter Password: ")

    # Login validation
    system.login(username, password)

except InvalidLoginError as e:
    print("Login Failed:", e)

except Exception as e:
    print("Error:", e)