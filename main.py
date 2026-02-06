import getpass
import os
from passService import passService

COMMAND = """"
WELCOME TO MY PASSWORD MANAGER APP...
1.Please enter your password
2.Please enter your usename
3.Please update your password
4.View a password
5.View all password
6.Delete a password
0.Exit       
        """
URL_NAME="Enter your URL here "

def main():
    file = os.path.password(URL_NAME)

    while True:
        print (COMMAND)
        user_choice =int(input())

    match user_choice:
        case 1:
            url = input(URL_NAME)
            _password = getpass.getpass('Please enter your password')

            try:
                password = Password(url=url,password=_password)
            except Exception as e:
                print ("Password you entered is incorrect")
                print (f"Value error {e}")

if __name__ == '__main__':
    pass