# ATM sumulation using do-while loop (while True + break)

print("===============welcome to PTM====================")

balance=1000.0

while True:
  print("\n ---- PTM Menu-------")
  print('1. check balance')
  print('2. Deposit Money')
  print('3. Withdraw Money')
  print('4. Exit!!!')

  choice=input('enter your choice (1-4)')

  if choice=='1':
    print(f"Your current balance is {balance}")

  elif choice=='2':
    amount=float(input('enter amount to be deposited...'))
    if amount>0:
      balance+=amount
      print(f"{amount} deposited successfully")
    else:
      print('Invalid amount.....')
  
  elif choice=='3':
    amount=float(input('enter amount to be withdrawn...'))
    if 0<amount<=balance:
      balance-=amount
      print(f"{amount} withdrawn successfully")
    elif amount>balance:
      print('Insufficient balance')
    else:
      print('Invalid withdrawal amount....')

  elif choice=='4':
    print('Thank You for using PTM. See U again!!!')
    break
  else:
    print('Invalid choice')

  continue



