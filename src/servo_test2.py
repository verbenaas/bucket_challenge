from servo import Servo          
from machine import Pin, PWM     
from time import sleep  

pwm = PWM(Pin("D8"), freq=50) #Servo anlegen
servo = Servo(pwm, 1600, 8250)

servo.goto(0)
sleep(2)

servo.goto(512)
sleep(2)

servo.goto(1024)
sleep(2)

servo.free()