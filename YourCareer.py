
while(True):
    print("1. Maths\n2. Biology\n3. Physics\n4. Chemistry")
    ch=int(input("Enter your one interest: "))
    print("====CAREER OPTIONS====")
    if ch==1:
        print("*Mathematician\n*Maths teacher\n*Finance")
        print(" ")
       
    elif ch==2:
        print("*Doctor\n*Bio teacher\n*Scientist")
        print(" ")
        
    elif ch==3:
        print("*Physicist\n*Physics teacher\n*Engineer")
        print(" ")
        
    elif ch==4:
        print("*Chemist\n*Chemistry teacher\n*Forensics")
        print(" ")
        
    else:
        print("Invalid input")
        exit()
