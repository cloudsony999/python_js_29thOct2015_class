names=['amitava','chumki','akshit','ankita','ahana']

for n in names:
  print(n)


print('-'*50)

for n in names:
  if n=='ankita':
    break
  print(n)


print('-'*50)

for n in names:
  if n=='akshit':
    continue
  print(n)

print('-'*50)


count=5
while count>0:
  print(count)
  count=count-1



print('-'*50)


count=1
while count<=5:
  print(count)
  count=count+1


# SUM OF FIRST 5 numbers

number=1
total=0

while number<=5:
  total+=number
  number+=1

print('Sum is {}'.format(total))

#PASS statement -> null operation in python

x=10


if x>5:
  pass

print('hi')



  

