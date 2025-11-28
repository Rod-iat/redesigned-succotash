#Simple auth page but advanced from hello.py? C'est parti!
import random
import validation
import database
from getpass import getpass 

def init():
    print("Welcome to Ed Bank")
    isOptionValid = False
   
    while isOptionValid == False:
        haveAccount = int(input("Do you have an account with us? \n (1) Yes (2) No \n"))
        if(haveAccount == 1):
            isOptionValid = True
            login()
        elif(haveAccount == 2):
            isOptionValid = True
            register()
        else:
            print("You have inputted an invalid option")
  
def register():
    email = input("Input your email: ")
    f_name = input("Input your first name: ")
    l_name = input("Input your last name: ")
    password = getpass("Create your password: ")
    
    acct_number = generateAcctNumber()
    is_user_created = database.create(acct_number, f_name, l_name, email, password)

    if is_user_created:
        print("==================================================")
        print("Login to your account")
        login()
    else:
        print('Something went wrong, please try again')
        register()



def login():

    useracct = input("Input Account Number: \n")
    is_valid_acct_number = validation.acct_number_validation(useracct)
    
    if is_valid_acct_number:
        userpassword = getpass("Input password: \n")

        user = database.authenticated_user(useracct, userpassword)

        if user:
            operations(user)

        print("Invalid account or password")
        login()

    else:
        print("Invalid account number")
        init()           


def operations(user):
    question = int(input("Welcome %s, What do you want to do today? \n (1) Withdraw \n (2) Deposit\n (3) Check Balance\n" % user[1]))

    if(question == 1):
        withdraw(user)
    elif(question == 2):
        deposit(user)
    elif(question == 3):
        checkbalance(user)
    else:
        print("Invalid input, try again:")
        operations(user)

def withdraw(user):
    pass


def deposit(user):
   pass


def checkbalance(user):
    pass


def generateAcctNumber():
    token = random.randrange(1000000000, 9999999999)
    print("==================================================")
    print("Registration Succesful \nYour account number is %d" %token)
    return token

### TEST 
init()