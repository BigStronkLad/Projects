# GONK (Generative OpenSource Neural Kompanion)
<!-- replace heading to name of prototype/robot -->
*By  Alan Aziz & Kasper Bilet*


## 1) Optimization
### YOLOv11
- We optimised the Yolo model for mobile platforms by exporting it to NCNN, which runs smoother than ONNX or the standard yolo.pt.
- Initially, we used ONNX; however, this had low FPS and a slow reaction. By switching to NCNN, we were able to process more frames per second, resulting in a faster response.
- MP4 will be attached/added before 26.11

### LLM 
- Since running a LLM natively would be computationally more complex and resource demanding we set up a pipeline using Microsoft Azure for voice to text, OpenAI backend for text to conversation response and 11Labs for a voice output given OpenAI's response. This pipeline uses the interweb for smooth and organic conversation.
- Were GONK to run the LLM natively, it would take increased time to generate a response and make the conversation less smooth, the response slower, and the conversation less organic.
- MP4 will be attached/added before 26.11


## 2) Firmware/software for the robot/prototype

### Run instructions
### Requirements
To run this code, you must first download all the requirements from the requirements.txt file.

```bash
pip install -r requirements.txt
```

### API Keys
You need three API Keys from different services, OpenAI, Microsoft Azure, and ElevenLabs.
Microsoft Azure also requires a region.
Put the API Keys in a .env file in the src directory.
The keys need to be named as 
```sh
AZURE_TTS_KEY=""
AZURE_TTS_REGION=""
OPENAI_API_KEY=""
ELEVENLABS_API_KEY=""
# Audio device configuration for Raspberry Pi
# Leave empty to use default microphone, or specify ALSA device name
# For USB microphones, try: "plughw:1,0", "hw:1,0", or "plughw:CARD=Device,DEV=0"
# Common USB mic values: plughw:1,0 (most common), hw:1,0, plughw:CARD=USB,DEV=0
AUDIO_DEVICE_NAME=""
```

### Running the script
Then just run the script

```bash
python chatgpt_character.py
```

When the script starts, it will prompt the user for a command, either "start", "jumpscare", "track" or "quit".

To start conversing, you need to type "start" then press enter, then you can talk into the microphone.
You then have to wait until what you have said has been registered and printed to the terminal.
You will then need to write "stop" and then press Enter.
This will then send your query to OpenAI for a response and 11Labs for a voice.
The jumpscare mode ("jumpscare") opens the camera, loads the YOLO model and waits until it detects a human, then plays a GIF, does some movement and plays an audio clip to try to scare the person in front of it.
The tracking mode ("track") opens the camera, loads the YOLO model and tries to track the person in front of it.
When you are finished, you will be prompted for a new command, which can be "quit", then enter to close the script or continue by again writing "start" then pressing enter.

### Issues
There is an issue where the last played mood gif will try to play even in idle.


## 3) Images from testing the robot


[![Image of the prototype in action](./poster/images/3.png)](./poster/main.pdf)

[![GIF of the prototype in action](./poster/images/3.gif)](./poster/main.pdf)


## 4) Poster


Read more on my poster about the robot [here](./poster/main.pdf). For information on
CAD files, go to [CAD files](./cad/).


## 5) Prototyping process

### Iteration 1
- **Task/milestone:** Make the robot able to recognise humans.
- **Requirements:**
    - Be able to recognise humans through the use of a camera.
- **Implementation:** See source files.
- **Testing:** Running the scripts to see if the model (Yolov11) can confidently recognise and label humans through the use of the camera. While running the script, it outputs where it detected humans, how confident it was and if the human was moving to the left or right. 
- **Evaluation:** Evaluating by running the script and seeing if it can confidently recognise humans in front of the camera. This would be evaluated live when testing the model to see if it works well.
- **Plan:**
    - Setting up the Yolov11 model, which has pretrained weights.
    - Running the model live with the camera to check if it's able to run on the camera.
    - Testing the model on the camera and seeing if it's able to recognise humans and correctly create bounding boxes with correct labelling.  

### Iteration 2
- **Task/milestone:** Make the animatronics able to move their arm and rotate their torso to follow humans.
- **Requirements:**
    - Be able to move its torso towards a human.
    - Be able to display emotions through arm gestures.
- **Implementation:** See source files 
- **Testing:** Making the YOLOv11 model able to recognise humans, then move the torso dynamixel to the person's direction. Creating a script able to move the torso based on where a human is located in front of the robot. Testing different arm gestures/moods on an audience of spectators watching.
- **Evaluation:** Physically testing to make sure that the robot centres the human in the middle of the camera picture by moving the body towards the human. Check if the arm movement displays the correct mood.
- **Plan:**
    - Make the YOLOv11 model able to recognise humans and what direction they are moving.
    - Make the model able to control the torso powered by a Dynamixel.
    - Display moods in the form of different arm gestures.
  
### Iteration 3
- **Task/milestone:** Make the robot able to converse with humans.
- **Requirements:**
    - Be able to recognise speech, create a response, and then respond verbally.
- **Implementation:** See source files.
- **Testing:** Speaking to the robot, see if it recognises speech. Then test if it's able to converse through an LLM. And, test its ability to converse. 
- **Evaluation:** Testing by conversing with the robot.
- **Plan:**
  - Use Microsoft Azure to convert speech into text.
  - Use OpenAI to take the text created as an input, then get a response.
  - Using ElevenLabs to convert the text response into speech.
  - Running these steps, we get the LLM pipeline currently being used.

    

## 6) Future work
A big part of what could have been done differently is to make the body of the robot larger to improve cable management. The current design has enough space for the current cables, but it is a tedious task to put them together. The robot was supposed to be modular and have easy-to-replace parts if needed, but in its current form, this would prove challenging. The design would need to be bigger and changed to a more modular design
