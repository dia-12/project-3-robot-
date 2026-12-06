from buildhat import Motor
from buildhat import ColorSensor
from basehat import LightSensor
#from basehat import Button
from basehat import LineFinder
from basehat import IMUSensor
import math

frontRightMotor = Motor('C')
frontLeftMotor = Motor('A')
cargoMotor = Motor('B')
leftLineFinder = LineFinder(16)
rightLineFinder = LineFinder(26)
lightSensor = LightSensor(6)
colorSensor = ColorSensor('D')
IMU = IMUSensor()
#button = Button(22)
frontRightSpeed = 0
frontLeftSpeed = 0
cargoMotorSpeed = 0

def lineTracking():
    magCount = 0
    try:
        while True:      

            leftLineVal = leftLineFinder.value
            rightLineVal = rightLineFinder.value
            totMag = magnetSensing()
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

            if totMag >= 450:
                magCount = magCount + 1
                print("mag count: ", magCount)
                if magCount == 1:
                    #frontRightMotor.run_for_seconds(1.5, -25)
                    #frontLeftMotor.run_for_seconds(1.5, 25)
                    frontLeftMotor.run_for_seconds(2.0, -30)
                    frontRightMotor.run_for_seconds(2.0, -30)
                    #frontLeftMotor.run_for_seconds(2.0, -30)
                    frontRightSpeed = 0
                    frontLeftSpeed = 0
                    print("going right")
                if magCount == 2:
                    cargoSpin()
            
            else:
                if rightLineVal == 1 and leftLineVal == 0:
                    frontRightMotor.run_for_seconds(.3, -10)
                    frontLeftMotor.run_for_seconds(.3, -25)
                    frontRightSpeed = 0
                    frontLeftSpeed = 0
                    print("going right")
                    
                elif leftLineVal == 1 and rightLineVal == 0:
                    frontLeftMotor.run_for_seconds(.3, 15)
                    frontRightMotor.run_for_seconds(.3, 35)
                    frontRightSpeed = 0
                    frontLeftSpeed = 0
                    print("going left")
                elif line:
                    frontRightSpeed = 25
                    frontLeftSpeed = -25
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
        
lineTracking()
   
