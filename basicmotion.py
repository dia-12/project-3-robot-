from buildhat import Motor
from basehat import LightSensor
#from basehat import Button
from basehat import LineFinder
from basehat import HallSensor
from basehat import IMUSensor

import time
import math

frontRightMotor = Motor('C')
frontLeftMotor = Motor('A')
cargoMotor = Motor('B')
leftLineFinder = LineFinder(16)
rightLineFinder = LineFinder(26)
lightSensor = LightSensor(6)
IMU = IMUSensor()
#button = Button(22)
frontRightSpeed = 0
frontLeftSpeed = 0
cargoMotorSpeed = 0

def cargoSpin():
    #if magnet is detected
    #cargoMotor.run_for_degrees(120, -60, True)
    cargoMotor.run_for_degrees(70, -60, True)

def lineTracking():
    try:
        while True:      

            #buttonValue = button.value
            leftLineVal = leftLineFinder.value
            rightLineVal = rightLineFinder.value
            

            xMag, yMag, zMag = IMU.getMag()
    
            totMag = math.sqrt(xMag * xMag + yMag * yMag + zMag * zMag)
    
            print("magnetic field magnitude: ", totMag)


        
            if lightSensor.light <= 560:
                line = True
            else:
                line = False
            print("right: ", rightLineVal)
            print("left: ", leftLineVal)
            print("center: ", line)

            if totMag >= 1400:
                cargoSpin()
                frontRightSpeed = 0
                frontLeftSpeed = 0
                
            else:
                if rightLineVal == 1 and leftLineVal == 0:
                    #frontRightSpeed = 10
                    #frontLeftSpeed = -30
                    frontRightMotor.run_for_seconds(1.5, -10)
                    frontLeftMotor.run_for_seconds(1.5, -25)
                    frontRightSpeed = 0
                    frontLeftSpeed = 0
                    print("going right")
                    
                elif leftLineVal == 1 and rightLineVal == 0:
                    frontLeftMotor.run_for_seconds(1.5, 15)
                    frontRightMotor.run_for_seconds(1.5, 35)
                    frontRightSpeed = 0
                    frontLeftSpeed = 0
                    print("going left")
                elif leftLineVal == 1 and rightLineVal == 1 or line:
                    frontRightSpeed = 30
                    frontLeftSpeed = -30
                    print("going straight")
                else:
                    frontRightSpeed = 0
                    frontLeftSpeed = 0
                    print("No lines detected")
        
            frontRightMotor.start(frontRightSpeed)
            frontLeftMotor.start(frontLeftSpeed)
            time.sleep(0.1)

    except KeyboardInterrupt:
        frontRightMotor.stop()
        frontLeftMotor.stop()
        cargoMotor.stop()
        print("program stopped")
        
#def magnetSensing():
 #   xMag, yMag, zMag = IMU.getMag()
    
  #  totMag = sqrt(xMag * xMag + yMag * yMag + zMag * zMag)
    
   # print("magnetic field magnitude: ", totMag)
    
        
lineTracking()
   
