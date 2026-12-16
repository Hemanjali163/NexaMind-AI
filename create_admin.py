from getpass import getpass
from backend.auth import create_user


username = input("Admin username: ")
email = input("Admin email: ")
password = getpass("Admin password: ")

success, message = create_user(
    username,
    email,
    password,
    "admin"
)

print(message)
