#1
print("hello world")
#2
a=1
b=2
temp=a
a=b
b=temp
print("Swapped values of a:",a,",","b:",b)
#3
print(type(a))
#4
c=int(input("enter decimal:"))
d=bin(c)
print("binary value:",d)
#5
e=int(input("enter binary:"))
f=hex(e)
print("hexadecimal value:",f)
#6
n1=2
n2=3
print(n1 & n2)
print(n1>n2 and n1<n2)
print(n1>n2 or n1<n2)


#7
a=int(input("enter a value:"))
b=int(input("enter b value:"))
print("Addition:",a+b)
print("Subraction:",a-b)
print("Multiplication:",a*b)
if(b==0):
 print("Invalid number ")
else:
 print ("Division:",a/b)
