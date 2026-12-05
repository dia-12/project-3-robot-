
import time
from buildhat import Motor
from basehat import UltrasonicSensor

# we have imported Motor for you but you will have to instantiate the left/right motors 
# according to where you plug them in. 
# Example: left_motor = Motor('A')
#          right_motor = Motor('B')
left_motor = Motor('A')
right_motor = Motor('B')

left_motor.speed(0)
right_motor.speed(0)

ultrasonic_sensor_port = 5 # assign ultrasonic sensor port to D5
dist = UltrasonicSensor(ultrasonic_sensor_port)

#button_port = 22 # assign button sensor for D22
#button = Button(button_port)

# Before button is pressed, your program will be stuck in this loop
#print("Press button on port 22 to run motors")
#button.wait_for_press()
#print("Starting...")

crashDist = 15

# Main logic    
try:
    while True:
        
        try:
            speedReg = 5
         
            left_motor.speed(speedReg)
            right_motor.speed(speedReg)
        
            if dist <= 25:
                speedSlow = 1
                left_motor.speed(speedSlow)
                right_motor.speed(speedSlow)
            if dist <= crashDist:
                left_motor.speed(4)
                right_motor.speed(2)
        #PUT YOUR LOGIC HERE
        #this infinite loop can be interrupted by ctrl+c a.k.a. keyboardInterrupt      

            time.sleep(.2) # hold each loop/iteration for .2 seconds

        except KeyboardInterrupt:
            print("You pressed ctrl+C...")
            left_motor.stop()
            right_motor.stop()
            break
             

except IOError as error:
    print(error)
except TypeError as error:
    print(error)
except KeyboardInterrupt:
    print("You pressed ctrl+C...")

