#!/usr/bin/env python3
from dynamixel_sdk import *


class dynamixel :

    TORQUE_ENABLE               = 1                             # Value for enabling the torque
    TORQUE_DISABLE              = 0      
     
    
    def __init__(self, id, min_pos, max_pos, mov_tresh, porthandler, baudrate, protocol=1.0):
        
        self.BAUDRATE = baudrate
        self.DXL_ID  = id
        self.DXL_MINIMUM_POSITION_VALUE = min_pos                      # Dynamixel will rotate between this value
        self.DXL_MAXIMUM_POSITION_VALUE = max_pos                      # and this value (note that the Dynamixel would not move when the position value is out of movable range. Check e-manual about the range of the Dynamixel you use.)
        self.DXL_MOVING_STATUS_THRESHOLD = mov_tresh
        
        self.protocol = protocol

        self.portHandler = porthandler
        self.packetHandler = PacketHandler(protocol)  
        self.portHandler.setBaudRate(self.BAUDRATE)
        


    def set_limits(self):
         # Disabling the torque to set limits
         self.packetHandler.write1ByteTxRx(self.portHandler, self.DXL_ID, 24, 0)
         
         #setting the limits
         self.packetHandler.write2ByteTxRx(self.portHandler, self.DXL_ID, 6, self.DXL_MINIMUM_POSITION_VALUE)
         self.packetHandler.write2ByteTxRx(self.portHandler, self.DXL_ID, 8, self.DXL_MAXIMUM_POSITION_VALUE)

    def get_position(self, dx):
        pos, result, error = dx.packetHandler.read2ByteTxRx(dx.portHandler, dx.DXL_ID, 36)
        return pos
    def torque_enable(self):
        self.packetHandler.write1ByteTxRx(self.portHandler, self.DXL_ID, 24, self.TORQUE_ENABLE)

    def torque_disable(self):
        self.packetHandler.write1ByteTxRx(self.portHandler, self.DXL_ID, 24, self.TORQUE_DISABLE)


    
