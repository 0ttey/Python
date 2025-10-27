'''
a. user registration:
    Requirements for customer  registration:
         1. firstname,  lastname , phone number,  email, nin, home adress,gender,
         state_of Origin , lga , dob
    staff requirement:
         firstname , lastname , email, phoneNumber ,gender
b. Deposit
c. withdrawal
d. checking Balance
e. Transfer Operation
f. update user account details
g. view user details
h. restrict user account
i. Delete user account


system users:
a. customer
b. staff
c. manager
'''

customers = []
staffs = []
manager = {"Username": "Manager", "Password": "123456"}

# define user class


class User:
    def __init__(self, firstname, lastname, email, phone, gender):
        self.firstname = firstname
        self.lastname = lastname
        self.email = email
        self.phone = phone
        self.gender = gender


class Customer(User):
    def __init__(self, firstname, lastname, email, phone, gender, nin, home_adress, occupation,  state_of_Origin, lga, dob):
        super().__init__(firstname, lastname, email, phone, gender)
        self.nin = nin
        self.home_address = home_adress
        self.occupation = occupation
        self.state_of_Origin = state_of_Origin
        self.lga = lga
        self.dob = dob

    def registerCustomer(self, account_number):
        new_customer = {
            "firstname": self.firstname,
            "lastname": self.lastname,
            "email": self.email,
            "phone_number": self.phone,
            "gender": self.gender,
            "nin": self.nin,
            "Home_ Address": self.home_address,
            "Occupation": self.occupation,
            "State_Of_Origin": self.state_of_Origin,
            "Local_Government": self.lga,
            "Date_Of_Birth": self.lga,
            "Account_Number": account_number,
            "Account_Balance": 0.00,
            "restricted": False
        }
        customers.append(new_customer)
        print(
            f"Registration was succesful. Your Account Number is : {account_number}")

    # method to handle deposit
    def depository(self, account_number, amount):
        for customer in "customers":
            if customer["account_number"] == account_number:
                new_bal = customer["balance"] + amount
                customer["balance"] = new_bal
            else:
                pass

    # method to handle withdrawal
    def withdrawmoney(self, account_number, amount):
        for customer in customers:
            if customer["account_number"] == account_number:
                if customer["restricted"]!=True:
                    if customer["balance"] > amount:
                        new_bal = customer["balance"]-amount
                        print(f"{amount} withdrawn from {customer["firstname"]} account")
                        customer["balance"] = new_bal
                    else:
                        print("Insufficient funds")
                else:
                    print("Access denied. Kindly contact customer care rep")
            else:
                pass

    #Method to handle checking customer balance
    def checkBalance(self, account_number):
        for customer in customers:
            if customer["account_number"] == account_number:
                if customer["restricted"]!=True:
                    print(f"{customers["firstname"]} {customer["lastname"]}balance is: {customer["balance"]}")
                else:
                    print("Access denied. Kindly contact customer care rep")
            else:
                pass

    #method to handle transfer operation
    def transferMoney(self, sender_account, receiver_account, amount):
        for customer in customers:
            if customer["account_number"]==sender_account:
                if customer["restricted"]!= True:
                    if customer["balance"]<= amount:
                        print("Insufficient funds")
                        return
                    else:
                        for receiver_customer in customers:
                            if receiver_customer["account_number"]==receiver_account:
                                receiver_customer["balance"]+=amount
                                customer["balance"]-=amount
                                print(f"{amount} has been successfully transferred to {receiver_customer["firstname"]}")
                else:
                    print("Access denied. Kindly contact customer service representative")

    # method to handle customer's detail update
    def updateDetails(self, *details):
        for customer in customers:
            if customer["account"]==item["account_number"]:
                for item in details:
                    if item["email"] and item["phone"]:
                        customer["email"]=item["email"]
                        customer["phone_number"]=item["phone"]
                        print("Customer's details submitted")
                    elif item["email"]==None and item["phone"]!=None:
                        customer["phone_number"]=item["phone"]
                        print("New phone has been submitted for changes")
                    elif item["email"]!=None and item["phone"]==None:
                        customer["email"]
                        print("New email address has been submitted for channges")

    # method to handle view user details operation
    def viewUserDetails(self, account_number):
        for customer in customers:
            if customer["account_number"]==account_number:
                print(f"Name: {customer["firstname"]} {customer["lastname"]}, Account Number:{customer["account_number"]}, Email Address: {customer["email"]}, Phone Number{customer["phone_number"]}, State of origin: {customer["state_of_origin"]}, LGA: {customer["lga"]}, Date of Birth: {customer["dob"]}, Account Balance: {customer["balance"]}, NIN: {customer["nin"]} Occupation: {customer["occupation"]}, Gender: {customer["gender"]}, Home Address: {customer["home_address"]}")
        #         return
            elif customer["account_number"] != account_number and customer==customers[-1] :
                print("Invalid account number")
        # return print("Invalid account number...")
        

        


class Staff (User):
    pass


class Manager:
    pass
