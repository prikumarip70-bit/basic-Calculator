print("1. addition\n2. subtraction\n3. multiplication\n4. division\n5. remainder")
m=int(input("enter the method : "))
total=0
mul=1
if m==2:
     sub=int(input("enter the first num :"))
if m==4:
     div=int(input("enter the first number that you want to divide:"))

if m==5:
     rem=int(input("enter the first num :"))

while True:
    num=input("enter the num (if you want to calculate press 'c'):")
    if num=='c': 
            break

    elif m==1:
        num=int(num)
        total+=num
    elif m==2:
         num=int(num)
         sub-=num

    elif m==3:
        num=int(num)
        mul*=num

    elif m==4:
         num=int(num)
         div=div/num

    elif m==5:
         num=int(num)
         rem=rem%num


    
if m==1:
    print("yourtotal is : ",total)

elif m==2:
    print("your difference is ",sub)

elif m==3:
    print("your product is : ",mul)

elif m==4:
     print(div)

elif m==5:
     print(rem)

else:
     print("something went wrong")