import smarthome_system

temp = 32
smarthome_system.activate('fan')
print("--- System Monitoring Active ---")
if temp > 30:
    print("High Temperature Detected!")
    smarthome_system.activate('fan')
else:
    print("Temperature is Normal.")
while temp > 30:
    print("Cooling... resetting system.")
    temp = 25
