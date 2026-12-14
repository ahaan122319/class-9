print("***********VEHICLE FOR RENT*************")
print("choose the vehicle")
print("choice a:bike")
print("choice b: car")
choice=input("enter the choice a or b")
if (choice=="a"or "A"):
    print("pick the type of bike")
    print("eneter 1 for scooty")
    print("eneter 2 for mountain bike")
    bike_choice=int(input("enter 1 or 2"))
    if bike_choice==1:
        print("you have chosen scooty")
    elif bike_choice==2:
        print("you have chosen mountain bike")

