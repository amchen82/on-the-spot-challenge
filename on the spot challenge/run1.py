from pybricks.hubs import PrimeHub
from pybricks.pupdevices import Motor
from pybricks.robotics import DriveBase
from pybricks.parameters import Port,Direction
from pybricks.tools import wait

hub = PrimeHub()
left_motor = Motor(Port.A,Direction.COUNTERCLOCKWISE)
right_motor = Motor(Port.E,Direction.CLOCKWISE)
RAM = Motor(Port.C)
LAM = Motor(Port.B)

wheel_diameter = 56
axle_track = 122
robot = DriveBase(left_motor,right_motor,wheel_diameter,axle_track)

robot.use_gyro(True)

robot.settings(straight_speed = 850,straight_acceleration= 800, turn_rate=800, turn_acceleration=800)
hub.imu.reset_heading(0)

if hub.imu.ready():
    robot.arc(-170,90)
    RAM.run_time(-350,700)
    LAM.run_time(450,700)
    robot.straight(-470)
    # robot.straight(1375)
    # # robot.turn(-90)    
    # # robot.straight(300)
    # RAM.run_time(800,1000)
    # LAM.run_time(-800,1000)
    # robot.straight(150)
    # robot.straight(-150)
    # robot.turn(190)
    # robot.straight(900)  