parking_duration= int(input("enter the duration : "))
if parking_duration<=2:
    bill= parking_duration*30
    print("total bill for parked hours: ",bill)
elif parking_duration<=5:
    bill = (2 * 30) + (parking_duration - 2) * 50
    print("total bill for parked hours:",bill)
else:
    bill = (2*30) + (3*50) + (parking_duration-5)*40
    print("total bill for parked hours: ",bill)


                            
