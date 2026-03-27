class userExsistingError(Exception):
    pass
class userpasswordstrengthError(Exception):
    pass

class user:
    user_name = set()

    def __init__(self,username,password,email,number):
        self.u_username = username
        self.u_password = password
        self.u_email = email
        self.u_number = number
        self.u_adduser()
        self.passwordvalidate()
        print("Account created...")

    def addUser(self):
         
         if self.u_userName in user.user_name:
             raise userExsistingError("user already exsist.. try with differnt username")
         else:
             user.user_name.add(self.u_userName)


    def passwordValidate(self):
        uc=lc=num=sc=0
        for i in self.u_password:
            if i.supper():
                uc = uc+1
            elif i.islower():
                lc = lc+1
            elif i.isdigit():
                num = num+1
            else:
                sc = sc+1


        if len(self.u_password)<8 or uc==0 or num ==0 or sc == 0:
        raise userpasswordstrengthError("your password is nit strong")


def main():
    try:
        userName = input("Enter your userName:")
        password = input("Enter your password:")
        email = input("Enter your email:")
        number = input("enter yor mobile number:")

        u = user(userName,password,email,number)
    except userpasswordstrengthError as e:
        print(e)
    except userExsistingError as e:
        print(e)
    except Exception as e:
        print("something wrong..")


main()
main()
                                
                                
