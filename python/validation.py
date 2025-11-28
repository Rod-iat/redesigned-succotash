def acct_number_validation(useracct):
    if (useracct):
        try:
            int(useracct)
            if(len(str(useracct)) == 10):
                return True

        except ValueError:
            #print('Account number should be an integer')
            return False
        
        except TypeError:
            #print("Invalid account type")
            return False
        
    return False
        
    
 