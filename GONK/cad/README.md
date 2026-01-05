GONK

*Part 2 of 4 of the project by Alan Aziz and Kasper Bilet*

## 1) CAD files

![Assembled view of the robot](./output/1assembled.png)

![Exploaded view of the robot](./output/2exploded.png)



## 2) 3D-print

![](./output/2physical_prototype.jpg)


| Part  | Material        | Quantity | Infill   | Layer hight
| ----- | --------------- | -------- | -------- | ------------
| base | [PolyMaker PLA](https://docs.rs-online.com/b4bb/A700000006921793.pdf) | 1  | 25 % | .2 mm     
| arm | [PolyMaker PLA](https://docs.rs-online.com/b4bb/A700000006921793.pdf) | 2  | 5 % | .2 mm   
| ax18_holster | [PolyMaker PLA](https://docs.rs-online.com/b4bb/A700000006921793.pdf) | 2  | 5 % | .2 mm  
| base_torso_link | [PolyMaker PLA](https://docs.rs-online.com/b4bb/A700000006921793.pdf) | 1  | 5 % | .2 mm     
| camera_holster | [PolyMaker PLA](https://docs.rs-online.com/b4bb/A700000006921793.pdf) | 1  | 5 % | .2 mm  
| cuff_RP3BP_link | [PolyMaker PLA](https://docs.rs-online.com/b4bb/A700000006921793.pdf) | 1  | 5 % | .2 mm     
| head_skeleton | [PolyMaker PLA](https://docs.rs-online.com/b4bb/A700000006921793.pdf) | 1  | 5 % | .2 mm   
| head_tv | [PolyMaker PLA](https://docs.rs-online.com/b4bb/A700000006921793.pdf) | 1  | 5 % | .2 mm  
| RP3BP_case_clips | [PolyMaker PLA](https://docs.rs-online.com/b4bb/A700000006921793.pdf) | 4  | 5 % | .2 mm     
| RP3BP_mountingplate | [PolyMaker PLA](https://docs.rs-online.com/b4bb/A700000006921793.pdf) | 1  | 5 % | .2 mm   
| RP3BP_top_plate | [PolyMaker PLA](https://docs.rs-online.com/b4bb/A700000006921793.pdf) | 1  | 5 % | .2 mm  
| spine | [PolyMaker PLA](https://docs.rs-online.com/b4bb/A700000006921793.pdf) | 1  | 5 % | .2 mm     
| spine_cuff | [PolyMaker PLA](https://docs.rs-online.com/b4bb/A700000006921793.pdf) | 1  | 5 % | .2 mm   
| spine_cuff_link | [PolyMaker PLA](https://docs.rs-online.com/b4bb/A700000006921793.pdf) | 1  | 5 % | .2 mm  


## 3) Schematics

See the schematics [here](./output/schematics.pdf).

## 4) Bill of materials


| Item | Description      | Quantity 
| ---- | ---------------- | -------- 
| 1    | [Dynamixel AX18](https://emanual.robotis.com/docs/en/dxl/ax/ax-18a/) | 3
| 1    | [Dynamixel AX12](https://emanual.robotis.com/docs/en/dxl/ax/ax-12a/) | 2
| 1    | Raspberry Pi 3 Model B+ | 1
| 1    | Raspberry Pi Camera Module 3 | 1 
| 1    | [LCD Screen](https://www.pjrc.com/store/display_ili9341_touch.html) | 1 
| 1    | Teensy | 1 
| 1    | [Sparkfun microphone](https://www.sparkfun.com/sparkfun-electret-microphone-breakout.html) | 1 
| 1    | Speaker | 1 
| 1    | MAX98357A | 1 

## 5) Future work

Printing larger, more complex parts proved difficult, forcing us to break them down into smaller components; to simplify the assembly and conceal the shoulder joint we pivoted to a new design inspired by Karen from SpongeBob, which preserves function while making the structure easier to fabricate and visually cohesive.

Accomplishments related to the goals in Assignment 4 include embedding an LCD display in the robot’s head to convey emotions and expressions; equipping each shoulder assembly with two Dynamixel actuators to form a 2‑DOF joint, enabling natural arm movement; and connecting the torso to the upper body via a Dynamixel actuator to permit torso rotation for locating and engaging humans.

Future work on the robot’s physical design includes options to add an outer shell to enclose the electronics and to design solutions for hiding the shoulder joints, improving aesthetics, protection, and user safety.
