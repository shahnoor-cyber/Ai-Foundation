#first part
def squ(n):
    print(n*n)

squ(6)
#2nd part
li=[80,90,70]
avg=(li[0]+li[1]+li[2])/3
print("average:",avg)
#third part
def grade(marks):
    if (marks>=70 and marks <=100):
        print("distinction")
    elif (marks>=50 and marks<=70):
        print("Pass")
    else:
        print("fail")
grade(59)