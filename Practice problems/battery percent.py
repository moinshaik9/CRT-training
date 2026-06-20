#total battery 
battery = int(input("enter battery"))

#declartion
usage_perhour = int(input("enter usage"))
time=0


while battery>=20: #until 20 loop
    battery = battery-usage_perhour
    time += 1# time = time+1
print("hours", time)
print("battery left",battery )

    
# ib=int(input("Enter initial battery persentage:"))
# ub=int(input("Enter Battery usage per hour:"))
# time=0

# while ib>=20:
#     ib=ib-ub
#     time+=1

# print("Hours:",time)
# print("Battery Left:",ib)