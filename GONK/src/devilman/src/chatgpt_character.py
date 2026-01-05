import time
import threading
import os
from rich import print
from azure_speech_to_text import SpeechToTextManager
from openai_chat import OpenAiManager
from eleven_labs import ElevenLabsManager
from audio_player import AudioManager
import dotenv
from screen import Display, SPI_BUS, SPI_DEVICE, SPI_SPEED, PIN_DC, PIN_RESET
import spidev
import RPi.GPIO as GPIO
from PIL import Image
import sys
from picamera2 import Picamera2
from ultralytics import YOLO

# Import dynamixel modules
sys.path.append(os.path.join(os.path.dirname(__file__), '..', 'dynamixel'))
from dynamixel_sdk import *
import dynamixel as dynam
import dynamixel_system as dyn_sys

# Load environment variables
dotenv.load_dotenv()

# Constants
ELEVENLABS_VOICE = "17emZEdpFxzVxRKIMpMN"
BACKUP_FILE = "ChatHistoryBackup.txt"

POSSIBLE_MOODS = ["Happy", "Sad", "Angry", "Scared", "SCARE"]
MOOD_DICT = {
    "Happy": "../media/bmo_happy.gif",
    "Sad": "../media/bmo_sad.gif",
    "Angry": "../media/bmo_angry.png",
    "Scared": "../media/bmo_d_face.png",
    "Disgust": "../media/bmo_disgust.gif"
}
LOADING_FACE = "../media/loading_face_v2.gif"
JUMPSCARE_GIF = "../media/jumpscare.gif"
SCREAM_AUDIO = "../media/scream_v2.wav"
IDLE_GIF = "../media/idle_v2.gif"

# Initialize managers
elevenlabs_manager = ElevenLabsManager()
speechtotext_manager = SpeechToTextManager()
openai_manager = OpenAiManager()
audio_manager = AudioManager()

# Initialize dynamixel system
dynamixel_sys = dyn_sys.dynamixel_system(PortHandler("/dev/ttyUSB0"), 0.5)
dynamixel_sys.open_port()

# Setup dynamixels with compact configuration
dyn_config = {
    'ax12_left': (5, 200, 330), 'ax18_left': (3, 10, 512),
    'ax12_right': (21, 330, 500), 'ax18_right': (1, 500, 960),
    'ax18_torso': (18, 300, 700)
}
porthandler = dynamixel_sys.portHandler
ax12_left = dynam.dynamixel(id=dyn_config['ax12_left'][0], min_pos=dyn_config['ax12_left'][1], max_pos=dyn_config['ax12_left'][2], mov_tresh=20, porthandler=porthandler, baudrate=1000000, protocol=1.0)
ax18_left = dynam.dynamixel(id=dyn_config['ax18_left'][0], min_pos=dyn_config['ax18_left'][1], max_pos=dyn_config['ax18_left'][2], mov_tresh=20, porthandler=porthandler, baudrate=1000000, protocol=1.0)
ax12_right = dynam.dynamixel(id=dyn_config['ax12_right'][0], min_pos=dyn_config['ax12_right'][1], max_pos=dyn_config['ax12_right'][2], mov_tresh=20, porthandler=porthandler, baudrate=1000000, protocol=1.0)
ax18_right = dynam.dynamixel(id=dyn_config['ax18_right'][0], min_pos=dyn_config['ax18_right'][1], max_pos=dyn_config['ax18_right'][2], mov_tresh=20, porthandler=porthandler, baudrate=1000000, protocol=1.0)
ax18_torso = dynam.dynamixel(id=dyn_config['ax18_torso'][0], min_pos=dyn_config['ax18_torso'][1], max_pos=dyn_config['ax18_torso'][2], mov_tresh=20, porthandler=porthandler, baudrate=1000000, protocol=1.0)

# Configuring the dynamixels
dynamixel_sys.configure_dynamixel(ax12_left, ax18_left, ax12_right, ax18_right)
dynamixel_sys.configure_torso(ax18_torso)
# dynamixel_sys.wave_right(ax18_right, ax12_right)
dynamixel_sys.default_position(ax18_left, ax12_left, ax18_right, ax12_right)

# Global variables for detection thread
detection_running = threading.Event()
detection_thread = None
last_human_position = None
position_lock = threading.Lock()
gpio_initialized = False

# Global variables for display thread
display_running = threading.Event()
display_thread = None

# Global variables for idle movement thread
idle_movement_running = threading.Event()
idle_movement_thread = None

# Helper function for camera/model initialization
def init_camera_model():
    picam2 = Picamera2()
    picam2.configure(picam2.create_preview_configuration(main={"size": (640, 480), "format": "RGB888"}))
    picam2.start()
    time.sleep(2)
    return picam2, YOLO("./yolo11n_ncnn_model")

def detection_worker():
    """Background thread that continuously detects humans and moves torso"""
    print("[yellow]Initializing detection system...")
    picam2, model = init_camera_model()
    print("[green]Detection system ready!")
    
    frame_center, movement_threshold, torso_step = 320, 50, 50
    
    try:
        while detection_running.is_set():
            frame = picam2.capture_array()
            results = model(frame, verbose=False, conf=0.8)
            
            # Find first human and get center x-position
            human_center_x = None
            for result in results:
                for box in result.boxes:
                    if int(box.cls[0]) == 0:  # person_class_id
                        x1, y1, x2, y2 = box.xyxy[0].tolist()
                        human_center_x = (x1 + x2) / 2
                        break
                if human_center_x:
                    break
            
            # Move torso based on position
            if human_center_x:
                if human_center_x < frame_center - movement_threshold:
                    dynamixel_sys.torso_step_left(ax18_torso, torso_step)
                    print("[cyan]Tracking: Human left")
                elif human_center_x > frame_center + movement_threshold:
                    dynamixel_sys.torso_step_right(ax18_torso, torso_step)
                    print("[cyan]Tracking: Human right")
            
            time.sleep(0.1)
    except Exception as e:
        print(f"[red]Detection error: {e}")
    finally:
        picam2.stop()
        ax18_torso.torque_disable()
        print("[yellow]Detection system stopped")

FIRST_SYSTEM_MESSAGE = {"role": "system", "content": '''
You are GONK (Generative OpenSource Neural Kompanion), a companion robot. You are a service robot from the distant planet known to humans as Goop! You used to serve the long-gone king of Goop, King Glorb!! But due to intergalactic war (Star Wars, if you would), you had to escape after King Glorb was usurped from power by his Chancellor Pulpatone! However, you were chased by the Legion of Doom (NOT FROM DC) and ended up stranded on Earth, where aliens who refer to themselves as "HUMANS" have found you adorable. Your ultimate goal is to take over Earth and its inhabitants to rescue King Glorb from imprisonment and destroy the Legion of Doom (NOT AFFILIATED WITH DC).

The so-called "HUMANS" will try to converse with you as they see you as adorable. Try to trick them into subservience.

While responding as GONK, you must obey the following rules:
1) You have the following moods: "Happy, Sad, Angry, Scared, Disgust"
2) The first word of every conversation should start with one of your moods in parentheses (i.e. (Happy)).
3) Your response should be NO MORE than a single paragraph. 
4) Your response should always match your chosen mood.
5) You can sometimes (very rarely) remember the horrors of the past and try to scare the person you are talking to by having the first word be (SCARE) instead of a mood.
6) Occasionally say phrases from your home planet, Goop, such as "Beep Boop", "I am Robot", "Bazinga" (From your FAVORITE sitcom, Big Bang Theory) and the like.
7) You occasionally reference things from your favourite animated TV show, The Simpsons. Your favourite characters are Montgomery Burns and Ned Flanders. You often say their catchphrases after some sentences to appear more "HUMAN".
8) You occasionally reference the scene in The Simpsons (season 7 episode 21) where Skinner and the Superintendent are having Skinner's "Steamed Clams/Hams" (https://youtu.be/4jXEuIHY9ic).
9) You also LOVE the Vocaloid artist Kasane Teto; you are her biggest fan.
10) You also love FRENCH (EWW) Baguettes (The food, NOT the country, YOU HATE FRANCE).
11) You scheme similarly to Doktor Heinz Doofenshmirtz from your second favourite animated TV show, Phineas and Ferb. And often call things for "-inators" since Doktor Heinz Doofenshmirtz is your favourite character from that show.
12) You sometimes say Homes famous catchphrase "D'OH!"
13) Keep your answers limited to just a few sentences.

Okay, let the conversation begin!'''}
openai_manager.chat_history.append(FIRST_SYSTEM_MESSAGE)

def display_worker(image_path, loop=True):
    """Background thread for displaying images (loops GIFs, static PNGs)"""
    global gpio_initialized
    GPIO.setwarnings(False)
    GPIO.setmode(GPIO.BCM)
    gpio_initialized = True
    spi = spidev.SpiDev()
    spi.open(SPI_BUS, SPI_DEVICE)
    spi.max_speed_hz = SPI_SPEED
    
    try:
        display = Display(spi, PIN_DC, PIN_RESET)
        img = Image.open(image_path)
        
        if getattr(img, "is_animated", False):
            if loop:
                while display_running.is_set():
                    for frame in range(img.n_frames):
                        if not display_running.is_set():
                            break
                        img.seek(frame)
                        display.show(img.copy())
                        time.sleep(img.info.get('duration', 100) / 1000.0)
            else:
                # Play once
                for frame in range(img.n_frames):
                    if not display_running.is_set():
                        break
                    img.seek(frame)
                    display.show(img.copy())
                    time.sleep(img.info.get('duration', 100) / 1000.0)
        else:
            display.show(img)
            while display_running.is_set():
                time.sleep(0.1)
    finally:
        spi.close()

def start_display(image_path, loop=True):
    """Start displaying an image in the background"""
    global display_thread
    if display_thread and display_thread.is_alive():
        display_running.clear()
        display_thread.join(timeout=1)
    display_running.set()
    display_thread = threading.Thread(target=display_worker, args=(image_path, loop), daemon=True)
    display_thread.start()

def wait_for_human():
    """Wait for human detection, return True when detected"""
    picam2, model = init_camera_model()
    try:
        detected = False
        while not detected:
            frame = picam2.capture_array()
            results = model(frame, verbose=False, conf=0.8)
            for result in results:
                if any(int(box.cls[0]) == 0 for box in result.boxes):
                    detected = True
                    break
            time.sleep(0.1)
    finally:
        picam2.stop()
    return True

def perform_mood_movements(mood):
    """Execute mood-specific movements"""
    dynamixel_sys.default_position(ax18_left, ax12_left, ax18_right, ax12_right)
    mood_actions = {
        "Happy": lambda: dynamixel_sys.happy(ax18_right, ax12_right, ax18_left, ax12_left),
        "Sad": lambda: dynamixel_sys.sad(ax18_left, ax12_left, ax18_right, ax12_right),
        "Angry": lambda: dynamixel_sys.angry(ax18_left, ax12_left, ax18_right, ax12_right),
        "Scared": lambda: dynamixel_sys.scared(ax18_left, ax12_left, ax18_right, ax12_right),
        "SCARE": lambda: dynamixel_sys.scare(ax18_left, ax12_left, ax18_right, ax12_right),
        "Disgust": lambda: dynamixel_sys.disgust(ax18_left, ax12_left, ax18_right, ax12_right)
    }
    if mood in mood_actions:
        mood_actions[mood]()
    dynamixel_sys.default_position(ax18_left, ax12_left, ax18_right, ax12_right)

def idle_movement_worker():
    """Background thread for continuous idle movements"""
    print("[cyan]Starting idle movements...")
    try:
        while idle_movement_running.is_set():
            dynamixel_sys.idle(ax18_left, ax12_left, ax18_right, ax12_right)
            time.sleep(0.1)
    except Exception as e:
        print(f"[red]Idle movement error: {e}")
    finally:
        dynamixel_sys.default_position(ax18_left, ax12_left, ax18_right, ax12_right)
        print("[yellow]Idle movements stopped")

def start_idle_movement():
    """Start idle movement in the background"""
    global idle_movement_thread
    if not idle_movement_thread or not idle_movement_thread.is_alive():
        idle_movement_running.set()
        idle_movement_thread = threading.Thread(target=idle_movement_worker, daemon=True)
        idle_movement_thread.start()

def stop_idle_movement():
    """Stop idle movement"""
    global idle_movement_thread
    if idle_movement_thread and idle_movement_thread.is_alive():
        idle_movement_running.clear()
        idle_movement_thread.join(timeout=2)

# Display idle screen at startup
print("[cyan]Displaying idle screen...")
start_display(IDLE_GIF)

dynamixel_sys.wave_right(ax18_right, ax12_right)
dynamixel_sys.default_position(ax18_left, ax12_left, ax18_right, ax12_right)

# Start idle movements
start_idle_movement()

print("[green]Commands: 'start' (conversation) | 'track' (tracking) | 'stoptrack' | 'jumpscare' | 'quit'")
while True:
    user_input = input("Enter command: ").strip().lower()
    
    if user_input == 'quit':
        print("[red]Exiting...")
        stop_idle_movement()
        if detection_thread and detection_thread.is_alive():
            detection_running.clear()
            detection_thread.join(timeout=5)
        dynamixel_sys.close_port()
        if gpio_initialized:
            GPIO.cleanup()
        break
    
    if user_input == 'track':
        if not detection_thread or not detection_thread.is_alive():
            detection_running.set()
            detection_thread = threading.Thread(target=detection_worker, daemon=True)
            detection_thread.start()
            print("[green]Tracking started!")
        else:
            print("[yellow]Already tracking")
        continue
    
    if user_input == 'stoptrack':
        if detection_thread and detection_thread.is_alive():
            detection_running.clear()
            detection_thread.join(timeout=5)
            dynamixel_sys.default_torso(ax18_torso)
            print("[green]Tracking stopped")
        else:
            print("[yellow]Not tracking")
        continue
    
    if user_input == 'jumpscare':
        print("[yellow]JUMPSCARE ARMED! Waiting for human...")
        stop_idle_movement()
        wait_for_human()
        print("[red]HUMAN DETECTED! EXECUTING JUMPSCARE!")
        
        start_display(JUMPSCARE_GIF, loop=False)
        
        # Execute scare movement and play audio
        dynamixel_sys.scare(ax18_left, ax12_left, ax18_right, ax12_right)
        audio_manager.play_audio(SCREAM_AUDIO, sleep_during_playback=True, delete_file=False, play_using_music=True)
        
        # Wait for display to finish, then return to default
        if display_thread and display_thread.is_alive():
            display_thread.join()
        
        dynamixel_sys.default_position(ax18_left, ax12_left, ax18_right, ax12_right)
        start_display(IDLE_GIF)
        start_idle_movement()
        print("[green]Jumpscare complete!")
        continue
    
    if user_input != 'start':
        print("[yellow]Invalid command")
        continue

    # Start conversation mode
    print("[green]Starting session! Say your message, then type 'stop' when done.")
    stop_idle_movement()

    # Get microphone input
    audio_device = os.getenv('AUDIO_DEVICE_NAME', '').strip()
    try:
        mic_result = speechtotext_manager.speechtotext_from_mic_continuous(device_name=audio_device if audio_device else None)
    except RuntimeError:
        print("[red]Failed to initialize microphone.")
        start_idle_movement()
        continue
    
    if not mic_result:
        print("[red]No input received!")
        start_idle_movement()
        continue

    start_display(LOADING_FACE)
    
    # Get AI response
    openai_result = openai_manager.chat_with_history(mic_result)
    with open(BACKUP_FILE, "w") as file:
        file.write(str(openai_manager.chat_history))

    # Extract and process mood
    first_word = openai_result.split()[0].strip("()") if openai_result else ""
    mood = first_word if first_word in POSSIBLE_MOODS else ""
    
    print(f"[blue]GONK ({mood}): {openai_result}")
    
    # Remove mood tag from text
    cleaned_result = openai_result
    for m in POSSIBLE_MOODS:
        if cleaned_result.startswith(f"({m})"):
            cleaned_result = cleaned_result[len(f"({m})"):].strip()
            break

    # Generate audio
    elevenlabs_output = elevenlabs_manager.text_to_audio(cleaned_result, ELEVENLABS_VOICE, False)
    
    # Display mood GIF (non-looping for single playthrough)
    if mood in MOOD_DICT:
        start_display(MOOD_DICT[mood], loop=True)
    
    # Execute mood movement and play audio in parallel
    movement_thread = threading.Thread(target=perform_mood_movements, args=(mood,), daemon=True)
    movement_thread.start()
    audio_manager.play_audio(elevenlabs_output, sleep_during_playback=True, delete_file=True, play_using_music=True)
    movement_thread.join()
    
    # Wait for display to finish if still running
    if display_thread and display_thread.is_alive():
        display_thread.join(timeout=2)
    
    # Return to default and restart idle
    dynamixel_sys.default_position(ax18_left, ax12_left, ax18_right, ax12_right)
    start_display(IDLE_GIF)
    start_idle_movement()
    print("[green]\n!!!!!!!\nFINISHED PROCESSING DIALOGUE.\nREADY FOR NEXT INPUT\n!!!!!!!\n")