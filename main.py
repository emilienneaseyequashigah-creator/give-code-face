print("YOU ARE WELCOME TO MY TROTRO FARE ESTIMATOR DEAR USER")
# Taking the information of my user
name=input("what is your name?   ")
distance=float(input("What distance are you travelling in km?        "))
time=float(input("what is the time now?       "))
fare = float(input("What is the usual transportation fee to your destination?    "))
if time <= 0 or distance <= 0:
    print("An error occured, try again      ")
elif 12<=time<=14:
    print("Congratulations",name, "it is peak time and you have a bonus")
    
    
    discount=fare* 0.15
    final_fare= fare-discount


    print("Your discount is:", discount)
    print("Your final fare is:", final_fare)
