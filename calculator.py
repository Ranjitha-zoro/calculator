while True:
    print('-----'*20)
    print('''
        1.Additon 
        2.Subtraction 
        3.multiplication 
        4.divison
        5.power
        6.modulus
        7.floor division
        8.Exit''')
    choice=int(input('Eanter your choice : '))
    if choice==8:
        break
    else:
        op1=int(input('enter the first operand : '))
        op2=int(input('enter the second operand : '))
        if choice==1:
            print(op1+op2)
        elif choice==2:
            if op1<op2:
                print('operand 1 must be grater than operand 2')
                op1=int(input('enter operand 1 : '))
                print(op1-op2)
            else:
                print(op1-op2)
        elif choice==3:
            print(op2*op1)
        elif choice==4:
            if op2==0:
                print('plz enter valid nor and it should not be zero')
                op2=int(input('enter the operand 2 : '))
                print(op1/op2)
            else:
                print(op1/op2)
        elif choice==5:
            print(op1**op2)
        elif choice==6:
            if op2==0:
                print('plz enter valid nor and it should not be zero')
                op2=int(input('enter the operand 2 : '))
                print(op1%op2)
            else:
                print(op1%op2)
        elif choice==7:
            if op2==0:
                print('plz enter valid nor and it should not be zero')
                op2=int(input('enter the operand 2 : '))
                print(op1//op2)
            else:
                print(op1//op2)
    
   
