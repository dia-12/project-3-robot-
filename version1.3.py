from buildhat import Motor
from buildhat import ColorSensor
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
colorSensor = ColorSensor('D')
IMU = IMUSensor()
ultra = UltrasonicSensor(24)

#---------------------------------------------------
#  Motor Helpers
#---------------------------------------------------
def drive(left, right):
    frontLeftMotor.start(left)
    frontRightMotor.start(right)

def stop():
    frontLeftMotor.stop()
    frontRightMotor.stop()

def driveFor(seconds, left, right):
    drive(left, right)
    time.sleep(seconds)
    stop()

#---------------------------------------------------
#  Sensor Helpers
#---------------------------------------------------
def magnetSensing():
    xMag, yMag, zMag = IMU.getMag()
    totMag = math.sqrt(xMag * xMag + yMag * yMag + zMag * zMag)
    return totMag

def centerOnLine():
    return colorSensor.get_color() == "black"

#---------------------------------------------------
#  Main Code
#---------------------------------------------------
def lineTracking(path):
    magCount = 0
    magnetWasNear = False
    try:
        while True:
            leftLineVal = leftLineFinder.value
            rightLineVal = rightLineFinder.value
            line = centerOnLine()
            totMag = magnetSensing()

            print("left:", leftLineVal, " center:", line, " right:", rightLineVal)
            print("magnetic field magnitude:", totMag)

            # only count a magnet when it first shows up
            magnetNear = totMag >= 450
            if magnetNear and not magnetWasNear:
                magCount = magCount + 1
                print("mag count:", magCount)

                if path == 'A':
                    pathA(magCount)
                elif path == 'B':
                    pathB(magCount)
                elif path == 'C':
                    pathC(magCount)
            magnetWasNear = magnetNear

            #value = ultra.getDist
            #if value != None and value < 15:
                #obstacleAvoid()

            if rightLineVal == 1 and leftLineVal == 0:
                driveFor(.3, 35, -15)
                print("going right")
            elif leftLineVal == 1 and rightLineVal == 0:
                driveFor(.3, -15, 35)
                print("going left")
            elif line:
                drive(20, 20)
                print("going straight")
            else:
                stop()
                print("No lines detected")

    except KeyboardInterrupt:
        stop()
        cargoMotor.stop()
        print("program stopped")


def cargoSpin():
    stop()
    cargoMotor.run_for_degrees(70, -60, True)

def obstacleAvoid():
    print("running obstacle avoid...")
    stop()
    driveFor(4, -20, 0)
    driveFor(1.3, 0, 35)
    driveFor(5, 25, 25)
    driveFor(.3, 25, -10)
    driveFor(1, 25, 25)
    driveFor(.3, 25, -10)
    driveFor(5, 25, 25)
    driveFor(.3, -15, 35)

def pathA(magCount):
    if magCount == 1:
        driveFor(2.0, 35, -20)
        print("turning right")
    if magCount == 2:
        cargoSpin()

def pathB(magCount):
    if magCount == 2:
        driveFor(1.0, 25, -10)
        print("turning right")
    if magCount == 3:
        cargoSpin()

def pathC(magCount):
    if magCount == 3:
        driveFor(1.0, 25, -10)
        print("turning right")
    if magCount == 4:
        cargoSpin()


path = input("Which path (A, B, or C): ")
lineTracking(path)
