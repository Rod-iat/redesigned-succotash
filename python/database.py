#create record
#read record
#update record
#delete record
#find record

import os
import validation

user_db_path = "C:/Users/user/Desktop/fullstack journey/python/data/userdata/"



def create(useracct, f_name, l_name, email, password):
    user_data = f_name + ", " + l_name + ", " + email + ", " + password + ", " + str(0)

    if does_acct_number_exist(useracct):
        return False
    
    if does_email_exist(email):
        print("User already exists")
        return False
    
    completion_state = False
    try:
        f = open(user_db_path +  str(useracct) + ".txt", "x")
         
    except FileExistsError:
        print('User already exists')

    else:
        f.write(str(user_data))
        completion_state = True

    finally:
        f.close()
        return completion_state

def read(useracct):
    is_valid_acct_number = validation.acct_number_validation(useracct)

    try:
        if is_valid_acct_number:
            f = open(user_db_path +  str(useracct) + ".txt", "r")
        else:
            f = open(user_db_path + useracct , 'r') 
    except FileNotFoundError:
        print("User not found")
    except FileExistsError:
        print("User doesn't exist")
    except TypeError:
        print("Invalid account number format")
    
    else:
        return f.readline()
    
    return False


def delete(useracct):
    is_delete_successful = False
    if os.path.exists(user_db_path + str(useracct) + ".txt"):
        try:
            os.remove(user_db_path + str(useracct) + ".txt")
            print("Account deleted")
            is_delete_successful = True

        except FileNotFoundError:
            print("User not found")

        finally:
            return is_delete_successful


def does_email_exist(email):
    all_users = os.listdir(user_db_path)

    for user in all_users:
        user_list = str.split(read(user), ',')
        if email in user_list:
            return True
    return False


def does_acct_number_exist(acct_number):
    all_users = os.listdir(user_db_path)

    for user in all_users:
        if user == str(acct_number) + ".txt":
            return True
    return False


  
def authenticated_user(acct_number, password):
    if does_acct_number_exist(acct_number):
        raw = read(acct_number)
        if raw:
            raw = raw.strip()[0:-1]
            user = raw.split(",")
            user = [u.strip().strip("'").strip('"') for u in user]

        if password == user[3]:
            return [acct_number] + user
    return False


