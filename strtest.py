print('------string analyzer--------------')


text=input('enter a sentence')

#String properties

print(f"original string: {text}")

print(f"length: {len(text)}")

print(f"upper: {text.upper()}")

print(f"lower: {text.lower()}")

print(f"Title: {text.title()}")

print(f"capitalize: {text.capitalize()}")

print(f"No of words: {len(text.split())}")

print(f"revered: {text[::-1]}")

#String condition 

print(f"starts with we: {text.startswith('we')}")

print(f"ends with python: {text.endswith('python')}")

print(f"only alphabets?: {text.isalpha()}")

print(f"only digits: {text.isdigit()}")

print(f"is the string alphaneumeric?: {text.isalnum()}")

old=input('enter a word to replace')
new=input('enter new word')
print(f"updated string: {text.replace(old,new)}")












