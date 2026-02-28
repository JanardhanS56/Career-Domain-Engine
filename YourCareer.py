
print("1. Maths\n2. Biology\n3. Physics\n4. Chemistry")
ch=int(input("Enter your one interest: "))
print("====CAREER OPTIONS====")
if ch==1:
    print("*Mathematician\n*Maths teacher\n*Finance")
elif ch==2:
    print("*Doctor\n*Bio teacher\n*Scientist")
elif ch==3:
    print("*Physicist\n*Physics teacher\n*Engineer")
elif ch==4:
    print("*Chemist\n*Chemistry teacher\n*Forensics")
else:
    print("Invalid output")
    exit()