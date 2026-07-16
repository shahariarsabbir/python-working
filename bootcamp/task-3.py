height=int(input("Enter your height in cm : "))
bill=0

if height >= 120:
    print("You can ride the rollercoster")
    age=int(input("Enter your age: "))
    if age <= 12:
        bill=5
        print("Child tickets are $5.")
    elif age <=18:
        bill=7
        print("Youths tickets are $7.")
    else:
        bill=12
        print("adults tickets are $12.")

    want_photo=input("Do you want to have take photo? type y for yes n for no: ")
    if want_photo == 'y':
        bill+=3
    
    print(f"Your Final Bill is ${bill}")
else:
    print("Sorry You Have To Grow Taller Before You Can Ride !")

