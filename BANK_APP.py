from random import random, randint
import datetime
customers=[]
staff=[]
manager={"username":"manager", "password":"1234567"}
# define user class
class User:
    def __init__(self, firstname, lastname, email, phone, gender):
        self.firstname= firstname
        self.lastname=lastname
        self.email=email
        self.phone=phone
        self.gender=gender

# customer class
class Customer(User):
    def __init__(self):
        pass
        # super().__init__(firstname, lastname, email, phone, gender)
        # self.nin=nin
        # self.home_address=home_address
        # self.occupation=occupation
        # self.state_of_origin=state_of_origin
        # self.lga=lga
        # self.dob=dob
    def registerCustomer(self,firstname, lastname, email, phone,gender, nin, home_address, occupation, state_of_origin, lga, dob, account_number):
        new_customer={
            "firstname":firstname,
            "lastname":lastname,
            "email":email,
            "phone_number":phone,
            "gender":gender,
            "nin":nin,
            "home_address":home_address,
            "occupation":occupation,
            "state_of_origin":state_of_origin,
            "dob":dob,
            "lga":lga,
            "account_number":account_number,
            "balance":0.00,
            "restricted":False,
            "created at": datetime.datetime.now()
        }
        customers.append(new_customer)
        print(f"Registration was successful. Your account number is: {account_number}")
    # method to handle deposit
    def depositMoney(self, account_number, amount):
        for customer in customers:
            if customer["account_number"]==account_number:
                new_bal=customer["balance"]+amount
                customer["balance"]=new_bal
                print("Deposit was successful.")
            else:
                print(customer)
                pass
                
    # method to handle withdrawal
    def withdrawMoney(self, account_number, amount):
        for customer in customers:
            if customer["account_number"]==account_number:
                if customer["restricted"] !=True:
                    if customer["balance"]>amount:
                        new_bal=customer["balance"]-amount
                        print(f"{amount} withdrawn from {customer["firstname"]} account")
                        customer["balance"]=new_bal
                    else:
                        print("Insufficient fund!")
                else:
                    print("Access denied. Kindly contact customer care representative")
            else:
                pass
        # method to handle check customer balance
    def checkBalance(self, account_number):
            for customer in customers:
                if customer["account_number"]==account_number:
                    if customer["restricted"]!=True:
                        print(f"{customer["firstname"]} {customer["lastname"]} balance is: {customer["balance"]}")
                    else:
                        print("Access denied. Kindly contact customer care representative")
                else:
                    pass

    # method to handle transfer operation
    def transferMoney(self, sender_account, receiver_account, amount):
        for customer in customers:
            if customer["account_number"]==sender_account:
                if customer["restricted"] != True:
                    if customer["balance"]<=amount:
                        print("Insufficient fund!")
                        return
                    else:
                        for receiver_customer in customers:
                            if receiver_customer["account_number"]==receiver_account:
                                receiver_customer["balance"]+=amount
                                customer["balance"]-=amount
                                print(f"{amount} has been succefully transfer to {receiver_customer["firstname"]}")
                else:
                    print("Access denied. Kindly contact customer care representative")



    # method to handle customer's detail update
    def updateDetails(self, *details):
        print(details)
        for customer in customers:
            # if customer["account_number"]==item["account_number"]:
            for item in details:
                if customer["account_number"]==item["account_number"]:
                    print(item)
                    if item["email"] and item["phone"]:
                        customer["email"]=item["email"]
                        customer["phone_number"]=item["phone"]
                        print("Customer's details submitted")
                    elif item["email"]== None and item["phone"]!=None:
                        customer["phone_number"]=item["phone"]
                        print("New phone number has submitted for changes")
                    elif item["email"]!= None and item["phone"]==None:
                        customer["email"]=item["email"]
                        print("New email address has submitted for changes")

    # method to handle view user details operation
    def viewUserDetails(self, account_number):
        for customer in customers:
            if customer["account_number"]==account_number:
                print(f"Name: {customer["firstname"]} {customer["lastname"]}, Account Number: {customer["account_number"]}, Eamil Address: {customer["email"]}, PHone Number: {customer["phone_number"]}, State of Origin: {customer["state_of_origin"]}, LGA: {customer["lga"]}, Date of Birth: {customer["dob"]}, Account Balance: {customer["balance"]}, NIN: {customer["nin"]} Occupation: {customer["occupation"]}, Gender: {customer["gender"]}, Home Address: {customer["home_address"]}")
                # return
            elif customer["account_number"]!=account_number and customer==customers[-1]:
                print("Invalid account number...")
            
        # return print("Invalid account number...")
        

    # method to handle account restriction
    def accountRestriction(self, account_number):
        for customer in customers:
            if customer["account_number"]==account_number:
                customer["restricted"]=True
                return print(f"{customer["firstname"]} account has been restricted.")
            elif customer["account_number"] !=account_number and customer==customers[-1]:
                return print("No account found. Kindly check the account number provided.")
            else:
                pass
            
            
    # method to handle delete account operation
    def deleteCustomer(self, account_number):
        for customer in customers:
            if customer["account_number"]==account_number:
                customers.remove(customer)
                return print(f"{customer["firstname"]} account has been deleted from the list.")
            elif customer["account_number"] !=account_number and customer==customers[-1]:
                return print("No account found. Kindly check the account number provided.")
            else:
                pass


# staff class
class Staff(User):
    def __init__(self):
        pass
        # self.staffList=[]

    # staff registration method
    def addStaff(self, staff_name, staff_id, email, phone, home_address, password):
        new_staff={
            "name":staff_name,
            "id":staff_id,
            "email":email,
            "phone_number":phone,
            "home_address":home_address,
            "password":password
        }
        staff.append(new_staff)
        return print(f"{staff_name} added successfully.\n Email: {email}, Password: {password}")
    
    # deposit for customer
    def depositForCustomer(self, staff_id, password):
        for staff_user in staff:
            if staff_user["id"]==staff_id and staff_user["password"]==password:
                customer_account=input("Enter customer account number: ")
                amount=float(input("Enter amount: "))
                customer=Customer()
                customer.depositMoney(customer_account, amount)
            elif staff_user["id"] != staff_id and staff_user["password"] != password and staff[-1] == staff_user:
                print("Inncorrect login credentials")

    # create account for customer
    def createAccountForCustomer(self, staff_id, password):
        for staff_user in staff:
            if staff_user["id"]==staff_id and staff_user["password"]==password:
                customer=Customer()
                firstname=input("Enter customer firstname: ")
                lastname=input("Enter customer lastname: ")
                email=input("Enter customer email address: ")
                phone=input("Enter customer phone number: ")
                nin=input("Enter customer NIN: ")
                home=input("Enter customer home address: ")
                gender=input("Enter customer gender: ")
                dob=input("Enter customer DOB: ")
                state = input("Enter customer state of origin: ")
                lga = input("Enter customer LGA: ")
                occupation=input("Enter customer occupation: ")
                account_number=randint(1111111111, 9999999999)
                customer.registerCustomer(firstname, lastname, email, phone, nin, home, gender, dob, state, lga, occupation, account_number)
            elif staff_user["id"] != staff_id and staff_user["password"] != password and staff[-1] == staff_user:
                print("Inncorrect login credentials")
    # method for staff to handle transfer
    def transfer(self, staff_id, password):
        for staff_user in staff:
            if staff_user["id"]==staff_id and staff_user["password"]==password:
                sender_account=input("Enter sender account number: ")
                receiver_account=input("Enter receiver account number: ")
                amount = float(input("Enter the amount to be transferred: "))
                customer=Customer()
                customer.transferMoney(sender_account, receiver_account, amount)
            elif staff_user["id"] != staff_id and staff_user["password"] != password and staff[-1] == staff_user:
                print("Inncorrect login credentials")

    #  preview customer details as a staff
    def previewDetails(self, staff_id, password):
        for staff_user in staff:
            if staff_user["id"]==staff_id and staff_user["password"]==password:
                customer_account=input("Enter customer account number: ")
                customer=Customer()
                customer.viewUserDetails(customer_account)
            elif staff_user["id"] != staff_id and staff_user["password"] != password and staff[-1] == staff_user:
                print("Inncorrect login credentials")

    # withdraw money for customer as staff
    def withdrawal(self, staff_id, password):
        for staff_user in staff:
            if staff_user["id"]==staff_id and staff_user["password"]==password:
                customer_account=input("Enter customer account number: ")
                amount=float(input("Enter amount to be withdrawn: "))
                customer=Customer()
                customer.withdrawMoney(customer_account, amount)
            elif staff_user["id"] != staff_id and staff_user["password"] != password and staff[-1] == staff_user:
                print("Inncorrect login credentials")

    # Restrict customer account access as a staff
    def restrict_account_access(self, staff_id, password):
        for staff_user in staff:
            if staff_user["id"]==staff_id and staff_user["password"]==password:
                customer_account=input("Enter customer account number: ")
                customer=Customer()
                customer.accountRestriction(customer_account)
            elif staff_user["id"] != staff_id and staff_user["password"] != password and staff[-1] == staff_user:
                print("Inncorrect login credentials")


class Manager:
    # create staff as a manager
    def createStaff(self, username, password):
        if username==manager["username"] and password==manager["password"]:
            new_staff=Staff()
            staff_name=input("Enter staff name: ")
            staff_id=input("Enter staff id: ")
            email=input("Enter staff email address: ")
            phone=input("Enter staff phone number: ")
            home_address=input("Enter staff home address: ")
            password=input("Create password for staff: ")
            new_staff.addStaff(staff_name, staff_id, email, phone, home_address, password)
        else:
            print("Incorrect login credentials.")
    
    # method for manager to restrict customer account
    def restrict_customer_access(self, username, password):
        if username==manager["username"] and password==manager["password"]:
            customer=Customer()
            account_number=input("Enter the customer account to be restricted: ")
            customer.accountRestriction(account_number)
        else:
            print("Incorrect login credentials.")

    #  method for manager to delete custome account
    def delete_customer_account(self, username, password):
        if username==manager["username"] and password==manager["password"]:
            customer=Customer()
            account_number=input("Enter the customer account to be deleted: ")
            customer.deleteCustomer(account_number)
        else:
            print("Incorrect login credentials.")
    
    # method for manager to view customer details
    def view_customer(self, username, password):
        if username==manager["username"] and password==manager["password"]:
            customer=Customer()
            account_number=input("Enter the customer account to be preview: ")
            customer.viewUserDetails(account_number)
        else:
            print("Incorrect login credentials.")

    
            
#main app 
class MainApp:
    def __init__(self):
        pass
    def appMenu(self):
        print("Welcome to Memic Bank App ")
        print("What do you want to perform?")
        print("1. Create Account for Customer as a staff")
        print("2. Deposit Money as a staff")
        print("3. Withdraw money as a staff")
        print("4. Transfer money as a customer")
        print("5. Transfer money as a staff")
        print("6. Update your account details")
        print("7. View customer details as a staff")
        print("8. View customer details as a bank manager")
        print("9. Restrict account access as a staff")
        print("10. Restrict account access as a bank manager")
        print("11. delete customer account as a bank manager")
        print("12. Add Staff as a Manager")
    def startApp(self):
        self.appMenu()
        staffObj=Staff()
        customerObj=Customer()
        managerObj=Manager()
        while True:
            choice=input("Enter a number between 1 and 12: ")
            match choice:
                case "1":
                    staffId=input("Enter your staff ID: ")
                    staffPassword=input("Enter your password: ")
                    staffObj.createAccountForCustomer(staffId, staffPassword)
                case "2":
                    staff_id=input("Enter your staff ID: ")
                    password=input("Enter your password: ")
                    staffObj.depositForCustomer(staff_id, password)
                case "3":
                    staffId=input("Enter your staff ID: ")
                    staffPassword=input("Enter your login password: ")
                    staffObj.withdrawal(staffId, staffPassword)
                case "4":
                    sender = input("Enter sender account: ")
                    receiver = input("Enter receiver account: ")
                    amount =input("Enter amount to be transfered: ")
                    customerObj.transferMoney(sender, receiver, amount)
                case "5":
                    staffId=input("Enter your staff ID: ")
                    staffPassword=input("Enter your password: ")
                    staffObj.transfer(staffId, staffPassword)
                case "6":
                    print("What do you want to update? ")
                    print("1. Email address")
                    print("2. Phone number")
                    print("3. Both")
                    update_Choice=input("Enter your email, 2. For phone number, 3. for both")
                    match update_Choice:
                        case "1":
                            customer_account=input("Enter Customer Account Number: ")
                            email=input("enter your email address")
                            customerObj.updateDetails({"email":email}, {"account_number":customer_account})
                        case "2":
                            customer_account=input("Enter Customer Account Number: ")
                            phone_number=input("Enter your phone number")
                            customerObj.updateDetails({"phone_number": phone_number}, {"account_number":customer_account})
                        case "3":
                            customer_account=input("Enter Customer Account Number: ")
                            email=input("Enter new email")
                            phone_number=input("Enter new phone  number")
                            customerObj.updateDetails({"email":email}, {"phone_number":phone_number}, {"account_number":customer_account})
                case "7":
                    staffId=input("Enter your staff ID: ")
                    staffPassword=input("Enter your password: ")
                    staffObj.previewDetails(staffId, staffPassword)
                case "8":
                    username=input("Enter login username: ")
                    password=input("Enter login password: ")
                    managerObj.view_customer(username, password)
                case "9":
                    staffId=input("Enter your staff ID: ")
                    staffPassword=input("Enter your password: ")
                    staffObj.restrict_account_access(staffId, staffPassword)
                case "10":
                    username=input("Enter login username: ")
                    password=input("Enter login password: ")
                    managerObj.restrict_customer_access(username, password)
                case "11":
                    username=input("Enter login username: ")
                    password=input("Enter login password: ")
                    managerObj.delete_customer_account(username, password)
                case "12":
                    username=input("Enter login username: ")
                    password=input("Enter login password: ")
                    managerObj.createStaff(username, password)


                    

# To start the application
# 1. create instance of MainApp class:
App=MainApp()
# 2. invoke the startApp method to let us begin:
App.startApp()