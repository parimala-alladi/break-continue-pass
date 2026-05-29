#BREAK
#The break statement is used to terminate the entire loop.

'''a=10
while a>1:
    print(a)
    a=a-1
    if a==6:
        break'''

'''a=10
while a>1:
    a=a-1
    if a==6:
        break
    print(a)'''

'''for i in range(20):
    if i==12:
        break
    print(i)'''

'''a="python"
if a=="h":
    break
print(a)''' #it raises  an error

'''a="python"
for i in a:
    if i=="h":
        break
    print(i)'''

    
#CONTINUE
#The continue statement is used to skip the current iteration and rest of the code will continue.

'''a=15
while a>2:
    a=a-1
    if a==10:
        continue
    print(a)'''


'''a=15
while a>2:
    a=a-1
    if a==10:
        continue
    print(a)'''


'''for i in range(25):
    if i==20:
        continue
    print(i)'''


'''a="python"
for i in range(a):
    if a=="h":
        continue
    print(i)'''
    
#PASS
#The pass statement is a null statement it does nothing but syntatically we need.

'''a=30
while a>10:
    print(a)
    a=a-1
    if a==15:
        pass'''
    
for i in range(15):
    if i==8:
        pass
    print(i)
