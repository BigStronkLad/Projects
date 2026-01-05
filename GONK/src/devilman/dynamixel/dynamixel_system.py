import time
from dynamixel_sdk import *
import random


class dynamixel_system:   
    def __init__(self, porthandler, sleep_time):
        self.portHandler = porthandler
        self.sleep_time = sleep_time
      
    def open_port(self):
        self.portHandler.openPort()
        print("Port Opened")

    def close_port(self):
        self.portHandler.closePort()
        print("Port Closed")
    
    def point_left(self, left_dynamixel18, left_dynamixel12):
    #Letting the dynamixels open for torque.

        left_dynamixel18.torque_enable()
        left_dynamixel12.torque_enable()
    
        #Sending goal positions to the dynamixels
        left_dynamixel18.packetHandler.write2ByteTxRx(left_dynamixel18.portHandler, left_dynamixel18.DXL_ID, 30, 200)
        left_dynamixel12.packetHandler.write2ByteTxRx(left_dynamixel12.portHandler, left_dynamixel12.DXL_ID, 30, 200)
        time.sleep(self.sleep_time)


        left_dynamixel18.torque_disable()
        left_dynamixel12.torque_disable()



    def point_right(self, right_dynamixel18, right_dynamixel12):
        #Letting the dynamixels open for torque.

        right_dynamixel18.torque_enable()
        right_dynamixel12.torque_enable()

        right_dynamixel18.packetHandler.write2ByteTxRx(right_dynamixel18.portHandler, right_dynamixel18.DXL_ID, 30, 800)
        right_dynamixel12.packetHandler.write2ByteTxRx(right_dynamixel12.portHandler, right_dynamixel12.DXL_ID, 30, 500)
        time.sleep(self.sleep_time)

        right_dynamixel18.torque_disable()
        right_dynamixel12.torque_disable()

    def default_position(self, left_dynamixel18, left_dynamixel12, right_dynamixel18, right_dynamixel12):
        right_dynamixel18.torque_enable()
        right_dynamixel12.torque_enable()
        left_dynamixel18.torque_enable()
        left_dynamixel12.torque_enable()

        right_dynamixel18.packetHandler.write2ByteTxRx(right_dynamixel18.portHandler, right_dynamixel18.DXL_ID, 30, 500)
        left_dynamixel18.packetHandler.write2ByteTxRx(left_dynamixel18.portHandler, left_dynamixel18.DXL_ID, 30, 500)
        time.sleep(self.sleep_time) 
        right_dynamixel12.packetHandler.write2ByteTxRx(right_dynamixel12.portHandler, right_dynamixel12.DXL_ID, 30, 500)

        left_dynamixel12.packetHandler.write2ByteTxRx(left_dynamixel12.portHandler, left_dynamixel12.DXL_ID, 30, 200)
        time.sleep(self.sleep_time)

        left_dynamixel18.torque_disable()
        left_dynamixel12.torque_disable()

        right_dynamixel18.torque_disable()
        right_dynamixel12.torque_disable()
    def happy(self, right_dynamixel18, right_dynamixel12, left_dynamixel18, left_dynamixel12):
        random_integer = random.randint(1, 4)
        rounds = random_integer
        self.default_position(left_dynamixel18, left_dynamixel12, right_dynamixel18, right_dynamixel12)

        right_dynamixel12.torque_enable()
        left_dynamixel12.torque_enable()

        while rounds > 0:
            right_dynamixel12.packetHandler.write2ByteTxRx(right_dynamixel12.portHandler, right_dynamixel12.DXL_ID, 30, 400)
            left_dynamixel12.packetHandler.write2ByteTxRx(left_dynamixel12.portHandler, left_dynamixel12.DXL_ID, 30, 300)
            time.sleep(self.sleep_time)
            right_dynamixel12.packetHandler.write2ByteTxRx(right_dynamixel12.portHandler, right_dynamixel12.DXL_ID, 30, 500)
            left_dynamixel12.packetHandler.write2ByteTxRx(left_dynamixel12.portHandler, left_dynamixel12.DXL_ID, 30, 200)
            time.sleep(self.sleep_time)
            rounds -= 1

        right_dynamixel12.torque_disable()
        left_dynamixel12.torque_disable()
    def configure_dynamixel(self, ax12_left, ax18_left, ax12_right, ax18_right):

        ax12_left.set_limits()
        ax18_left.set_limits() 
        ax12_right.set_limits()
        ax18_right.set_limits()

        self.default_position(ax18_left, ax12_left, ax18_right, ax12_right)

    def configure_torso(self, ax18_torso):
        ax18_torso.set_limits()
        self.default_torso(ax18_torso)
    
    def default_torso(self, ax18_torso):
        ax18_torso.torque_enable()

        ax18_torso.packetHandler.write2ByteTxRx(ax18_torso.portHandler, ax18_torso.DXL_ID, 30, 500)
        time.sleep(self.sleep_time)

        ax18_torso.torque_disable()

    def torso_step_left(self, dx, step):
        current = dx.get_position(dx)
        new_pos = current + step

        # clamp to defined limits to stay safe
        new_pos = max(dx.DXL_MINIMUM_POSITION_VALUE, min(dx.DXL_MAXIMUM_POSITION_VALUE, new_pos))

        dx.torque_enable()
        dx.packetHandler.write2ByteTxRx(dx.portHandler, dx.DXL_ID, 30, new_pos)

    def torso_step_right(self, dx, step):
        current = dx.get_position(dx)
        new_pos = current - step

        new_pos = max(dx.DXL_MINIMUM_POSITION_VALUE, min(dx.DXL_MAXIMUM_POSITION_VALUE, new_pos))

        dx.torque_enable()
        dx.packetHandler.write2ByteTxRx(dx.portHandler, dx.DXL_ID, 30, new_pos)

    def scare(self, left_dynamixel18, left_dynamixel12, right_dynamixel18, right_dynamixel12):
        left_dynamixel18.torque_enable()
        left_dynamixel12.torque_enable()
        right_dynamixel18.torque_enable()
        right_dynamixel12.torque_enable()

        left_dynamixel18.packetHandler.write2ByteTxRx(left_dynamixel18.portHandler, left_dynamixel18.DXL_ID, 30, 100)
        left_dynamixel12.packetHandler.write2ByteTxRx(left_dynamixel12.portHandler, left_dynamixel12.DXL_ID, 30, 300)
        right_dynamixel18.packetHandler.write2ByteTxRx(right_dynamixel18.portHandler, right_dynamixel18.DXL_ID, 30, 900)
        right_dynamixel12.packetHandler.write2ByteTxRx(right_dynamixel12.portHandler, right_dynamixel12.DXL_ID, 30, 400)
        time.sleep(self.sleep_time)

        left_dynamixel18.torque_disable()
        left_dynamixel12.torque_disable()
        right_dynamixel18.torque_disable()
        right_dynamixel12.torque_disable()

    def wave_right(self, right_dynamixel18, right_dynamixel12):
        right_dynamixel18.torque_enable()
        right_dynamixel12.torque_enable()

        right_dynamixel18.packetHandler.write2ByteTxRx(right_dynamixel18.portHandler, right_dynamixel18.DXL_ID, 30, 900)
        right_dynamixel12.packetHandler.write2ByteTxRx(right_dynamixel12.portHandler, right_dynamixel12.DXL_ID, 30, 500)
        time.sleep(self.sleep_time)

        right_dynamixel12.packetHandler.write2ByteTxRx(right_dynamixel12.portHandler, right_dynamixel12.DXL_ID, 30, 300)
        time.sleep(self.sleep_time)

        right_dynamixel12.packetHandler.write2ByteTxRx(right_dynamixel12.portHandler, right_dynamixel12.DXL_ID, 30, 500)
        time.sleep(self.sleep_time)

        right_dynamixel12.packetHandler.write2ByteTxRx(right_dynamixel12.portHandler, right_dynamixel12.DXL_ID, 30, 300)
        time.sleep(self.sleep_time)

        right_dynamixel12.packetHandler.write2ByteTxRx(right_dynamixel12.portHandler, right_dynamixel12.DXL_ID, 30, 500)
        time.sleep(self.sleep_time)

        right_dynamixel18.torque_disable()
        right_dynamixel12.torque_disable()

    def scared(self, left_dynamixel18, left_dynamixel12, right_dynamixel18, right_dynamixel12):
        left_dynamixel12.torque_enable()
        left_dynamixel18.torque_enable()
        right_dynamixel12.torque_enable()
        right_dynamixel18.torque_enable()

        left_dynamixel18.packetHandler.write2ByteTxRx(left_dynamixel18.portHandler, left_dynamixel18.DXL_ID, 30, 100)
        left_dynamixel12.packetHandler.write2ByteTxRx(left_dynamixel12.portHandler, left_dynamixel12.DXL_ID, 30, 300)
        right_dynamixel18.packetHandler.write2ByteTxRx(right_dynamixel18.portHandler, right_dynamixel18.DXL_ID, 30, 900)
        right_dynamixel12.packetHandler.write2ByteTxRx(right_dynamixel12.portHandler, right_dynamixel12.DXL_ID, 30, 400)
        time.sleep(self.sleep_time)

        left_dynamixel18.torque_disable()
        left_dynamixel12.torque_disable()
        right_dynamixel18.torque_disable()
        right_dynamixel12.torque_disable()

    def angry(self, left_dynamixel18, left_dynamixel12, right_dynamixel18, right_dynamixel12):
        left_dynamixel12.torque_enable()
        left_dynamixel18.torque_enable()
        right_dynamixel12.torque_enable()
        right_dynamixel18.torque_enable()

        left_dynamixel18.packetHandler.write2ByteTxRx(left_dynamixel18.portHandler, left_dynamixel18.DXL_ID, 30, 50)
        left_dynamixel12.packetHandler.write2ByteTxRx(left_dynamixel12.portHandler, left_dynamixel12.DXL_ID, 30, 300)
        right_dynamixel18.packetHandler.write2ByteTxRx(right_dynamixel18.portHandler, right_dynamixel18.DXL_ID, 30, 950)
        right_dynamixel12.packetHandler.write2ByteTxRx(right_dynamixel12.portHandler, right_dynamixel12.DXL_ID, 30, 400)
        time.sleep(self.sleep_time)

        left_dynamixel18.torque_disable()
        left_dynamixel12.torque_disable()
        right_dynamixel18.torque_disable()
        right_dynamixel12.torque_disable()

      
    def sad(self, left_dynamixel18, left_dynamixel12, right_dynamixel18, right_dynamixel12):
        left_dynamixel12.torque_enable()
        left_dynamixel18.torque_enable()
        right_dynamixel12.torque_enable()
        right_dynamixel18.torque_enable()

        left_dynamixel18.packetHandler.write2ByteTxRx(left_dynamixel18.portHandler, left_dynamixel18.DXL_ID, 30, 100)
        right_dynamixel18.packetHandler.write2ByteTxRx(right_dynamixel18.portHandler, right_dynamixel18.DXL_ID, 30, 900)
        right_dynamixel12.packetHandler.write2ByteTxRx(right_dynamixel12.portHandler, right_dynamixel12.DXL_ID, 30, 300)
        left_dynamixel12.packetHandler.write2ByteTxRx(left_dynamixel12.portHandler, left_dynamixel12.DXL_ID, 30, 400)
        time.sleep(self.sleep_time)

        left_dynamixel18.torque_disable()
        left_dynamixel12.torque_disable()
        right_dynamixel18.torque_disable()
        right_dynamixel12.torque_disable()

    def disgust(self, left_dynamixel18, left_dynamixel12, right_dynamixel18, right_dynamixel12):
        left_dynamixel12.torque_enable()
        left_dynamixel18.torque_enable()
        right_dynamixel12.torque_enable()
        right_dynamixel18.torque_enable()

        
        right_dynamixel18.packetHandler.write2ByteTxRx(right_dynamixel18.portHandler, right_dynamixel18.DXL_ID, 30, 800)
        right_dynamixel12.packetHandler.write2ByteTxRx(right_dynamixel12.portHandler, right_dynamixel12.DXL_ID, 30, 500)

        left_dynamixel18.packetHandler.write2ByteTxRx(left_dynamixel18.portHandler, left_dynamixel18.DXL_ID, 30, 200)
        left_dynamixel12.packetHandler.write2ByteTxRx(left_dynamixel12.portHandler, left_dynamixel12.DXL_ID, 30, 200)
        time.sleep(self.sleep_time)

        left_dynamixel18.torque_disable()
        left_dynamixel12.torque_disable()
        right_dynamixel18.torque_disable()
        right_dynamixel12.torque_disable()
    def idle(self, left_dynamixel18, left_dynamixel12, right_dynamixel18, right_dynamixel12):   
        self.default_position(left_dynamixel18, left_dynamixel12, right_dynamixel18, right_dynamixel12)

        left_dynamixel12.torque_enable()
        left_dynamixel18.torque_enable()
        right_dynamixel12.torque_enable()
        right_dynamixel18.torque_enable()
    
        right_dynamixel18.packetHandler.write2ByteTxRx(right_dynamixel18.portHandler, right_dynamixel18.DXL_ID, 30, 600)
        right_dynamixel12.packetHandler.write2ByteTxRx(right_dynamixel12.portHandler, right_dynamixel12.DXL_ID, 30, 400) #arm down
        time.sleep(self.sleep_time)
        right_dynamixel18.packetHandler.write2ByteTxRx(right_dynamixel18.portHandler, right_dynamixel18.DXL_ID, 30, 500)
        right_dynamixel12.packetHandler.write2ByteTxRx(right_dynamixel12.portHandler, right_dynamixel12.DXL_ID, 30, 500)  #arm up
        left_dynamixel18.packetHandler.write2ByteTxRx(left_dynamixel18.portHandler, left_dynamixel18.DXL_ID, 30, 200)
        left_dynamixel12.packetHandler.write2ByteTxRx(left_dynamixel12.portHandler, left_dynamixel12.DXL_ID, 30, 200)
        time.sleep(self.sleep_time)
        left_dynamixel18.packetHandler.write2ByteTxRx(left_dynamixel18.portHandler, left_dynamixel18.DXL_ID, 30, 400)
        right_dynamixel12.packetHandler.write2ByteTxRx(right_dynamixel12.portHandler, right_dynamixel12.DXL_ID, 30, 400) #arm down
        right_dynamixel18.packetHandler.write2ByteTxRx(right_dynamixel18.portHandler, right_dynamixel18.DXL_ID, 30, 600)
        left_dynamixel12.packetHandler.write2ByteTxRx(left_dynamixel12.portHandler, left_dynamixel12.DXL_ID, 30, 300)
        time.sleep(self.sleep_time)
        right_dynamixel18.packetHandler.write2ByteTxRx(right_dynamixel18.portHandler, right_dynamixel18.DXL_ID, 30, 500)
        right_dynamixel12.packetHandler.write2ByteTxRx(right_dynamixel12.portHandler, right_dynamixel12.DXL_ID, 30, 500) #arm up
        left_dynamixel18.packetHandler.write2ByteTxRx(left_dynamixel18.portHandler, left_dynamixel18.DXL_ID, 30, 200)
        left_dynamixel12.packetHandler.write2ByteTxRx(left_dynamixel12.portHandler, left_dynamixel12.DXL_ID, 30, 200)
        time.sleep(self.sleep_time)
        left_dynamixel18.packetHandler.write2ByteTxRx(left_dynamixel18.portHandler, left_dynamixel18.DXL_ID, 30, 400)
        right_dynamixel12.packetHandler.write2ByteTxRx(right_dynamixel12.portHandler, right_dynamixel12.DXL_ID, 30, 400) #arm down
        right_dynamixel18.packetHandler.write2ByteTxRx(right_dynamixel18.portHandler, right_dynamixel18.DXL_ID, 30, 600)
        left_dynamixel12.packetHandler.write2ByteTxRx(left_dynamixel12.portHandler, left_dynamixel12.DXL_ID, 30, 300)

        time.sleep(self.sleep_time)
        self.default_position(left_dynamixel18, left_dynamixel12, right_dynamixel18, right_dynamixel12)

        left_dynamixel18.torque_disable()
        left_dynamixel12.torque_disable()
        right_dynamixel18.torque_disable()
        right_dynamixel12.torque_disable()
