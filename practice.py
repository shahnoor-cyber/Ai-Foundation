'''fruits=["apple","banana","grape","mango","orange"]
print(fruits)

#[--List--]

marks=[45,87,67,54,90,34,69,89,50,23,12,45]
print(marks[2])
print(marks[4])
print(marks[0])
print(marks[-2])# printing reverse the elemenet form the list litsname[-1]

#[--Slicing--]

print(marks[:3])
print(marks[1:4])
print(marks[:-2])
print(marks[::2])
print("length of the list",len(marks))
marks[5]=43
print(marks)

#adding elements in lists

list=[1,2,3]
print(list)
list.append(4,5)
print(list)

student=["name = harish","age=",20,"place=mumbai"]
print(student)

#Dictionary
student_detail={
    "name":"arush",
    "age":21,
    "city":"jammu",
    "is_student":True
}
print(student_detail["name"])

#dictionaryname[key]=new
student_detail["name"]="piyush"
print(student_detail)

#adding new key pair in the dictionary
student_detail["email"]="abc@gmail.com"
print(student_detail)
#display the all key in the dictionary
print(student_detail.keys())
#display the all values in the dictionary
print(student_detail.values())


#condition statemets
marks=56
if (marks>=40):#make sure condition were aligned inside the brackets
    print("passed")
else:
    print("failed")
    

num=int(input("enter your number: "))
if (num%2==0):
    print("even")
else:
    print("odd")

mon=int(input("enter the amount to withdrawl: "))
if (mon<=10000):
    print("withdrawl successfull")
else:
    print("insufficient balance")


a=int(input("enter the num: "))
b=int(input("enter the num: "))
if (a>b):
    print("greater is:" ,a)
elif (a==b):
    print("both are equal")
else:
    print("greater is :",b)
 
a=int(input("enter the num: "))
b=int(input("enter the num: "))
c=int(input("enter the num: "))
if (a>b and a>c):
    print("greater is:" ,a)
elif (b>a and b>c):
    print("greater is:",b)
else:
    print("greater is :",c)

num=int(input("enter your marks: "))
if (num>=90 and num<=100):
    print("grade A")
elif (num>=80 and num<=89):
    print("grade B")
elif (num>=70 and num<=79):
    print("grade B")
elif (num>=60 and num<=69):
    print("grade C")
else :
    print("grade F")

num=float(input("enter your amount: "))
if (num>=5000):
    discount_amount= 0.20

elif (num>=3000 and num<=4999):
    discount_amount=0.10
else:
    discount_amount=0

units=(float(input("enter the units:")))
if units>=100:
    bill=units*2
elif (units>=101 and units<=300):
    bill=units*5
elif (units>300):
    bill=units*8
print("total bill is", bill)

wei=float(input("enter your weight: "))
hei=float(input("enter your height: "))
bmi=wei/(hei*hei)
print(bmi)
if (bmi<18.5):
    print("underweight")
elif (bmi>=18.5 and bmi<=24.9):
    print("Normal")
elif (bmi>=25 and bmi<=29.9):
    print("overweight")
else: 
    print("obese")

#Loop:
for i in range(1,11):
    print(i)

#runnning for loop in dict
student={
    "name":"arush",
    "age":21,
    "city":"jammu",
    "is_student":True
}
for key, value in student.items():
    print(key,value)
for i in range(1,21):
    if (i%2==0):
         print(i)

num=int(input("enter your number from 1-10: "))
for i in range(1,11):
    re=num*1
    print()
'''

#function to greet user
def greet():
    print("hello worls")
# functon call
greet()
def add(a,b):
    print(a+b)
n1=int(input("enter number:"))
n2=int(input("enter number: "))
result=add(n1,n2)
print()