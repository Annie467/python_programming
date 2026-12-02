water_level=int(input("enter the water level in tank:"))
if water_level ==0:
    print("the water is empty")
elif water_level <=25 :
    print("the water is at low level")
elif water_level<=75:
    print("the water is at medium level")
elif water_level <=99:
    print("the water is at high level")
else:
    print("the water is full")
          
