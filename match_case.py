n1=int(input('enter 1st no'))
n2=int(input('enter 2nd no'))

op=input('enter operation')
match op:
  case "+":
    print("result: ",(n1+n2))
  case "-":
    print("result: ",(n1-n2))
  case "*":
    print("result: ",(n1*n2))
  case "/":
    print("result: ",(n1/n2))
  case "//":
    print("result: ",(n1//n2))
  case "**":
    print("the result to power {} and {} is {}".format(n1,n2,(n1**n2)))

  
  
