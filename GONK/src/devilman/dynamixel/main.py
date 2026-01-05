from dynamixel_sdk import *
import dynamixel as dynam
import dynamixel_system as dyn_sys

# Configuration parameters
port = "/dev/ttyUSB0" #Change this to port controlling the dynamixels.
BAUDRATE = 1000000
protocol = 1.0
sleep_time = 0.5  #Time that the dynamixels wait after every move before starting a new move, or disabling torque.
porthandler = PortHandler(port)

#Creating the dynamixel system and opening port
dyn_sys = dyn_sys.dynamixel_system(porthandler, sleep_time)
dyn_sys.open_port()


#Dynamixel setup for left arm
ax12_left = dynam.dynamixel(id=5,min_pos=200,max_pos=330,mov_tresh=20, porthandler=porthandler, baudrate=BAUDRATE, protocol=protocol)
ax18_left = dynam.dynamixel(id=3,min_pos=10,max_pos=512,mov_tresh=20, porthandler=porthandler, baudrate=BAUDRATE, protocol=protocol)
#Dynamixel setup for right arm
ax12_right = dynam.dynamixel(id=21,min_pos=330,max_pos=500,mov_tresh=20, porthandler=porthandler, baudrate=BAUDRATE, protocol=protocol)
ax18_right = dynam.dynamixel(id=1,min_pos=500,max_pos=960,mov_tresh=20, porthandler=porthandler, baudrate=BAUDRATE, protocol=protocol)

#Dynamixel for torso 
ax18_torso = dynam.dynamixel(id=18,min_pos=10,max_pos=1000,mov_tresh=20, porthandler=porthandler, baudrate=BAUDRATE, protocol=protocol)

#Configuring the dynamixels. Setting default and limits.
dyn_sys.configure_dynamixel(ax12_left, ax18_left, ax12_right, ax18_right)
dyn_sys.configure_torso(ax18_torso)

help = "1 for close, Enter 2 for default position, 3 to point left, 5 to point right, 6 for up down, 7 for torso default, 8 for torso step right, 9 for torso step left:"

x = "start"
while x != "stop":
   x = str(input(help)).lower()
   
   if x == "default":
      dyn_sys.default_position(ax18_left, ax12_left, ax18_right, ax12_right)
      dyn_sys.default_position(ax18_left, ax12_left, ax18_right, ax12_right)

   elif x == "pointl":
      dyn_sys.point_left(ax18_left, ax12_left)

   elif x == "pointr":
      dyn_sys.point_right(ax18_right, ax12_right)

   elif x == "happy":
      dyn_sys.happy(ax18_right, ax12_right, ax18_left, ax12_left)

   elif x == "defaultt":
      dyn_sys.default_torso(ax18_torso)
      dyn_sys.default_torso(ax18_torso)
   
   elif x == "stepl":
      dyn_sys.torso_step_left(ax18_torso, step=20)
  
   elif x == "stepr":
      dyn_sys.torso_step_right(ax18_torso, step=20)
    
   elif x == "scare":
      dyn_sys.scare(ax18_left, ax12_left, ax18_right, ax12_right) 
      dyn_sys.scare(ax18_left, ax12_left, ax18_right, ax12_right)

   elif x == "wave":
      dyn_sys.default_position(ax18_left, ax12_left, ax18_right, ax12_right)
      dyn_sys.wave_right(ax18_right, ax12_right)
      dyn_sys.default_position(ax18_left, ax12_left, ax18_right, ax12_right)

   elif x == "angry":
      dyn_sys.angry(ax18_left, ax12_left, ax18_right, ax12_right)

   elif x == "sad":
      dyn_sys.sad(ax18_left, ax12_left, ax18_right, ax12_right)

   elif x == "scared":
      dyn_sys.scared(ax18_left, ax12_left, ax18_right, ax12_right)

   elif x == "disgust":
      dyn_sys.disgust(ax18_left, ax12_left, ax18_right, ax12_right)
      
   elif x == "idle":
      dyn_sys.idle(ax18_left, ax12_left, ax18_right, ax12_right)  



       
dyn_sys.close_port()