import re

def get_name():
    while True:
        name = input("Enter your name: ").strip()
        if name:
            return name
        else:
            print("❌ Name cannot be empty. Try again.")

def get_age():
    while True:
        try:
            age = int(input("Enter your age (1–120): "))
            if 1 <= age <= 120:
                return age
            else:
                print("❌ Age must be between 1 and 120.")
        except ValueError:
            print("❌ Invalid number. Please enter digits only.")

def get_email():
    pattern = r'^[\w\.-]+@[\w\.-]+\.\w+$'
    while True:
        email = input("Enter your email: ").strip()
        if re.match(pattern, email):
            return email
        else:
            print("❌ Invalid email format. Example: name@example.com")

def get_password():
    pattern = r'^(?=.*[A-Z])(?=.*\d)(?=.*[@#$%^&+=!]).{8,}$'
    while True:
        password = input("Create a password: ").strip()
        if re.match(pattern, password):
            return password
        else:
            print("❌ Password must have:")
            print("- At least 8 characters")
            print("- One uppercase letter")
            print("- One number")
            print("- One special character (@#$%^&+=!)")

print("=== User Registration Form ===")

name = get_name()
age = get_age()
email = get_email()
password = get_password()

print("\n✅ Registration Successful!")
print("Name     :", name)
print("Age      :", age)
print("Email    :", email)
print("Password : ******** (hidden for security)")
