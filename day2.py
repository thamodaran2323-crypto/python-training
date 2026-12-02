"""#1 total and average mark
total=0

for i in range(5):
    a=int(input("Enter ur marks"+str(i+1)+":"))#using + because it take only one arugument in input statement .so + helps to link it
    total+=a
average=total/5
print("Total marks for 5 subjects:",total)
print("Average of the mark:",average)
#2 simple interest
p=int(input("enter principle amount:"))
i=int(input("enter interest rate:"))
t=int(input("enter time period:"))
si=p+i+t/100
print("Simple interest:",si)
#3 bank balance
balance=50000
a=int(input("Enter 1 for deposit and 2 for withdrawal:"))
match a:
    case 1:
        deposit=int(input("Enter deposit amount:"))
        balance+=deposit        

    case 2:
        withdraw=int(input("Enter withdraw amount:"))
        if(withdraw<=balance):
            balance-=withdraw
    case _:
        print("Invalid choice")
            
print("Total bank balance:",balance)
#4 conditional statements
#i if
age=18
if age>=18:
    print("ur are elibible")

#ii if-else
a=int(input("enter num:"))
if(a%2==0):
    print("even number")
else:
    print("odd num")

#iii elif
m=int(input("enter mark:"))
if(m>=90):
    print("A grade")
elif(m>=70):
    print("b grade")
elif(m>=50):
    print("c grade")
else:
    print("Fail")
#iv nested if
un=str(input("Enter username:"))
pw=str(input("Enter password:"))
if un=="thamo":
    if pw=="123":
        print("login successful")
    else:
        print("Invalid password")
else:
    print("invalid username")"""
#v ternary
age=int(input("Enter age:"))
salary=float(input("Enter salary:"))
loan=print("loan transaction successful")if(age>=40 and salary>=50000)else print("not elibible for loan")


   
    
    










    
        


