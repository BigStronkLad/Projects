# LLM pipeline
The LLM pipeline is based on DougDougs chatbot from [DougDoug Repo](https://github.com/DougDougGithub/Babagaboosh)
# In case of USB microphone
Run the following command on Raspberry pi:

```bash
arecord -l
```

Output could be:

```bash
arecord -l
**** List of CAPTURE Hardware Devices ****
card 2: Microphones [Blue Microphones], device 0: USB Audio [USB Audio]
Subdevices: 1/1
Subdevice #0: subdevice #0
```

Then configure the .env file to have the right microphone:

```sh
AUDIO_DEVICE_NAME="plughw:2,0"
```