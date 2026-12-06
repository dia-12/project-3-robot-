from buildhat import Motor
from buildhat import ColorSensor
from basehat import LightSensor
from basehat import UltrasonicSensor
from basehat import LineFinder
from basehat import IMUSensor
import math
import time

frontRightMotor = Motor('C')
frontLeftMotor = Motor('A')
cargoMotor = Motor('B')
leftLineFinder = LineFinder(16)
rightLineFinder = LineFinder(26)
lightSensor = LightSensor(6)
colorSensor = ColorSensor('D')
IMU = IMUSensor()
ultra = UltrasonicSensor(24)
#button = Button(22)
frontRightSpeed = 0
frontLeftSpeed = 0
cargoMotorSpeed = 0

def lineTracking(path):
    magCount = 0
    frontRightSpeed = 0
    frontLeftSpeed = 0
    try:
        while True:      

            leftLineVal = leftLineFinder.value
            rightLineVal = rightLineFinder.value
            totMag = magnetSensing()
            value = ultra.getDist
            print("distance value: ", value)
            print("magnetic field magnitude: ", totMag)


        
            #if lightSensor.light <= 480:
                #ine = True
            #else:
                #line = False
            if colorSensor.get_color() == "black":
                line = True
            else:
                line = False
                
            print("right: ", rightLineVal)
            print("left: ", leftLineVal)
            print("center: ", line)
            #if(value != None and value < 15):
                #obstacleAvoid()

            if totMag >= 450:
                magCount = magCount + 1
                print("mag count: ", magCount)
            
            if path == 'A':
                pathA(magCount)
                    
            elif path == 'B':
                pathB(magCount)
                
            elif path == 'C':
                pathC(magCount)
            
        
            if rightLineVal == 1 and leftLineVal == 0:
                frontRightMotor.run_for_seconds(.3, -15)
                frontLeftMotor.run_for_seconds(.3, -35)
                print("going right")
                    
            elif leftLineVal == 1 and rightLineVal == 0:
                frontLeftMotor.run_for_seconds(.3, 15)
                frontRightMotor.run_for_seconds(.3, 35)
                print("going left")
            elif line:
                frontRightSpeed = 20
                frontLeftSpeed = -20
                print("going straight")
            else:
                frontRightSpeed = 0
                frontLeftSpeed = 0
                print("No lines detected")
        
            frontRightMotor.start(frontRightSpeed)
            frontLeftMotor.start(frontLeftSpeed)
            #time.sleep(0.1)

    except KeyboardInterrupt:
        frontRightMotor.stop()
        frontLeftMotor.stop()
        cargoMotor.stop()
        print("program stopped")
   
        
def magnetSensing():
    xMag, yMag, zMag = IMU.getMag()
    totMag = math.sqrt(xMag * xMag + yMag * yMag + zMag * zMag)        
    print("magnetic field magnitude: ", totMag)
    return totMag
    
def cargoSpin():
    #if magnet is detected
    #cargoMotor.run_for_degrees(120, -60, True)
    cargoMotor.run_for_degrees(70, -60, True)
    
def obstacleAvoid():
    print("running obstacle avoid...")
    frontRightMotor.stop()
    frontLeftMotor.stop()
    frontLeftMotor.run_for_seconds(4, 20)
    frontRightMotor.run_for_seconds(1.3, 35)
    frontRightMotor.start(25)
    frontLeftMotor.start(-25)
    time.sleep(5)
    frontRightMotor.stop()
    frontLeftMotor.stop()
    frontRightMotor.run_for_seconds(.3, -10)
    frontLeftMotor.run_for_seconds(.3, -25)
    frontRightMotor.start(25)
    frontLeftMotor.start(-25)
    time.sleep(1)
    frontRightMotor.stop()
    frontLeftMotor.stop()
    frontRightMotor.run_for_seconds(.3, -10)
    frontLeftMotor.run_for_seconds(.3, -25)
    frontRightMotor.start(25)
    frontLeftMotor.start(-25)
    time.sleep(5)
    frontRightMotor.stop()
    frontLeftMotor.stop()
    frontLeftMotor.run_for_seconds(.3, 15)
    frontRightMotor.run_for_seconds(.3, 35)
    
def pathA(magCount):
    if magCount == 1:
        frontRightMotor.run_for_seconds(2.0, -20)
        frontLeftMotor.run_for_seconds(2.0, -35)
        print("going right")
    if magCount == 2:
        cargoSpin()

def pathB(magCount):
    if magCount == 2:
        frontRightMotor.run_for_seconds(1.0, -10)
        frontLeftMotor.run_for_seconds(1.0, -25)
        print("going right")
    if magCount == 3:
        cargoSpin()
    
def pathC(magCount):
    if magCount == 3:
        frontRightMotor.run_for_seconds(1.0, -10)
        frontLeftMotor.run_for_seconds(1.0, -25)
        print("going right")
    if magCount == 4:
        cargoSpin()
path = input("Which path (A,B, or C): ")      
lineTracking(path)
   
