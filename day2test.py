#1.shopping system
p=float(input("Purchase amount:"))
if(p>=10000):
    discount=(p*20)/100
    p-=discount
    print("20% discount from the purchase amount:",discount)
    print("Total purchase amount with discount:",p)
elif(p>=5000 and p<=10000):
    discount=(p*10)/100
    p-=discount
    print("10% discount from the purchase amount:",discount)
    print("Total purchase amount with discount:",p)
elif(p>=2000 and p<=5000):
    discount=(p*5)/100
    p-=discount
    print("5% discount from the purchase amount:",discount)
    print("Total purchase amount with discount:",p)
else:
    print("no discount for purchased amount")
#2.Withdrawal system
bal=5000
print("Balance amount:",bal)
w=int(input("Withdraw amount:"))
if(bal>=w):
    if(w%100==0):
        if(w>=0):
           bal-=w
           if(bal<1000):
              print("minimum balance of 1000 should be maintained")
           else:
              print("Remaining Total balance :",bal)
        
        else:
            print("withdrawal amount should be greater than zero")
    else:
        print("It is not the multiple of hundred")
        
    
    
else:
    print("Balance amount is insufficient to withdraw")
#3.day
day=str(input("Enter a day(mon,tue,wed,thurs,fri,sat,sun):"))
if(day=="mon"or day=="tue"or day=="wed"or day=="thurs"or day=="fri"):
    print("It is working day")
elif(day=="sat"or day=="sun"):
    print("it is holiday")
else:
    print("invalid text")
#4.leap year
year=int(input("Enter a year:"))
if(year%/4==0):
    print("It is leap year")
else:
    print("not leap year")
#5.mobile recharge
print("Plan 1:Rs.199 -1 GB per day for 28 days")
print("Plan 2:Rs.299 -2 GB per day for 28 days")
print("Plan 3:Rs.499 -3 GB per day for 56 days")
recharge=int(input("Select plan number:"))
match recharge:
    case 1:
        print("plan 1 is selected")
        print("pay Rs.199 for recharge")
        amount=int(input("pay amount:"))
        if(amount==199):
            print("Recharge is successful")
        else:
            print("recharge declined")
    case 2:
        print("plan 2 is selected")
        print("pay Rs.299 for recharge")
        amount=int(input("pay amount:"))
        if(amount==299):
            print("Recharge is successful")
        else:
            print("recharge declined")
    case 3:
        print("plan 3 is selected")
        print("pay Rs.499 for recharge")
        amount=int(input("pay amount:"))
        if(amount==499):
            print("Recharge is successful")
        else:
            print("recharge declined")
    case _:
        print("Invalid plan is selected")-
print("recharge process completed")
        
            

















    
        

    
