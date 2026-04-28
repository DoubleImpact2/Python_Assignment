#Assignment 2
class Phone:
    def __init__(self, brand, model, price):
        self.brand = brand
        self.model = model
        self.price = price

phone1 = Phone("Eye phone", "XR", 180000)
phone2 = Phone("Samsung", "Galaxy", 250000)
phone3 = Phone("Tecno", "Camon", 200000)

print(phone1.brand)
print(phone2.model)
print(phone3.price)



# Assignment 3
def check_loan_eligibility(age, income, credit_score, has_criminal_record):
    if age < 18:
        print("Your loan is rejected")
    
    elif income < 50000:
        print("Your loan is rejected")

    elif credit_score < 600:
        print("Your loan is rejected")

    elif has_criminal_record == True:
        print("Your loan is rejected")

    else:
        print("Your loan is Approved") 


check_loan_eligibility(18, 50000, 600, False)
check_loan_eligibility(18, 40000, 500, False)
check_loan_eligibility(1, 5000, 60, True)



# Assignment 4
def login_system(username, password, is_verified, attempts):
    if attempts >= 3:
        print("Account Locked") 

    elif username == "" or password == "":
        print("Invalid Input")

    elif username != "admin" or password != 1234:
        print("Incorrect Credentials")

    elif is_verified == False:
        print("Please verify your account")
    
    else:
        print("Login Successful")


login_system("admin", 1234, True, 2)
login_system("Ikpa", 1234, True, 3)
login_system("Chukwuemeka", 1254, False, 8)

