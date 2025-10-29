'''
U need 2 enter username pwd and email to register in the app.
after register now u need 2 login.
python should validate u by comparing given username with the registered username
then only u will be allowed.same as password
'''

import getpass as g

username=input('register username')
pwd=g.getpass('enter password')
email=input('enter email')

print('--------------Registration Complete---------------')

print('--------------Now try to login---------------')


login_username=input('enter username for login')
login_pwd=g.getpass('enter password for login')

if login_username==username and login_pwd==pwd:
  print('welcome to the application with username {} and password {} and email {}'.format
        (login_username,login_pwd,email))
else:
  print("LOGIN FAILED...............")
