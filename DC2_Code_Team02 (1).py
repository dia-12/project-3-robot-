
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
ultrasonic = UltrasonicSensor(ultrasonic_sensor_port)

#define variables
dist = 10
crashDist = 15
slowDist = 25
turnTime = 1
sideTime = 2
passTime = 3

def get_distance():
    dist = ultrasonic.get_distance()
    return dist

def forward ():
    left_motor.speed(5)
    right_motor.speed(5)
    print("Moving forward")

def stop():
    left_motor.stop()
    right_motor.stop()
    print("Stopping robot")
    
def slow():
    left_motor.speed(1)
    right_motor.speed(1)
    
def turn_right():
    left_motor.speed(4)
    right_motor.speed(-4)
    print("Turning right")
    
def turn_left():
    left_motor.speed(-4)
    right_motor.speed(4)
    print("Turning left")

def avoid_obstacle():
    
    stop()
    time.sleep(0.2)
    
    turn_right()
    time.sleep(turnTime)
    
    forward()
    time.sleep(sideTime)
    
    turn_left()
    time.sleep(turnTime)
    
    forward()
    time.sleep(passTime)
    
    turn_left()
    time.sleep(turnTime)
    
    forward()
    time.sleep(sideTime)
    
    turn_right()
    time.sleep(turnTime)
    
    stop()
 
if dist <= crashDist:
    stop()
    turn_right()
    
elif dist <= 25:
    slow()
    print("Slow down")
    
else: 
    forward()
    
# Main logic    
try:
    while True:
        
        dist = get_distance()
        print("Distance:", dist)
        
        if dist is None or dist <= 0:
            stop()
        elif dist <= crashDist:
            avoid_obstacle()
        elif dist <= slowDist:
            slow()
        else:
            forward()
            
        time.sleep(0.1)
        
except KeyboardInterrupt:
    print("Program stopped")
    stop()       
             

except IOError as error:
    print(error)
except TypeError as error:
    print(error)
except KeyboardInterrupt:
    print("You pressed ctrl+C...")

