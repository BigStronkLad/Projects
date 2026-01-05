import pygame
import time
import os
import asyncio
import wave
import subprocess
import dotenv

# Load environment variables
dotenv.load_dotenv()

class AudioManager:

    def __init__(self, use_aplay=True):
        """
        Parameters:
        use_aplay (bool): If True, use aplay for hardware-specific playback (I2S DAC). If False, use pygame.
        """
        self.use_aplay = use_aplay
        self.speaker_device = os.getenv('SPEAKER_DEVICE_NAME', '').strip()
        
        if not self.use_aplay:
            # Use higher frequency to prevent audio glitching noises
            # Use higher buffer because why not (default is 512)
            pygame.mixer.init(frequency=48000, buffer=1024) 

    def play_audio(self, file_path, sleep_during_playback=True, delete_file=False, play_using_music=True):
        """
        Parameters:
        file_path (str): path to the audio file
        sleep_during_playback (bool): means program will wait for length of audio file before returning
        delete_file (bool): means file is deleted after playback (note that this shouldn't be used for multithreaded function calls)
        play_using_music (bool): means it will use Pygame Music, if false then uses pygame Sound instead (only applies if not using aplay)
        """
        if self.use_aplay:
            # Use aplay for I2S DAC hardware output
            print(f"Playing file with aplay: {file_path}")
            cmd = ['aplay']
            if self.speaker_device:
                cmd.extend(['-D', self.speaker_device])
            cmd.append(file_path)
            
            if sleep_during_playback:
                # Run aplay and wait for it to complete
                subprocess.run(cmd)
            else:
                # Run aplay in background
                subprocess.Popen(cmd)
            
            # Delete the file
            if delete_file:
                try:
                    os.remove(file_path)
                    print(f"Deleted the audio file.")
                except PermissionError:
                    print(f"Couldn't remove {file_path} because it is being used by another process.")
        else:
            # Use pygame for playback
            print(f"Playing file with pygame: {file_path}")
            if not pygame.mixer.get_init(): # Reinitialize mixer if needed
                pygame.mixer.init(frequency=48000, buffer=1024)
            if play_using_music:
                # Pygame Music can only play one file at a time
                pygame.mixer.music.load(file_path)
                pygame.mixer.music.play()
            else:
                # Pygame Sound lets you play multiple sounds simultaneously
                pygame_sound = pygame.mixer.Sound(file_path) 
                pygame_sound.play()

            if sleep_during_playback:
                # Calculate length of WAV file
                with wave.open(file_path, 'rb') as wav_file:
                    frames = wav_file.getnframes()
                    rate = wav_file.getframerate()
                    file_length = frames / float(rate)

                # Sleep until file is done playing
                time.sleep(file_length)

                # Delete the file
                if delete_file:
                    # Stop Pygame so file can be deleted
                    # Note: this will stop the audio on other threads as well, so it's not good if you're playing multiple sounds at once
                    pygame.mixer.music.stop()
                    pygame.mixer.quit()
                    try:  
                        os.remove(file_path)
                        print(f"Deleted the audio file.")
                    except PermissionError:
                        print(f"Couldn't remove {file_path} because it is being used by another process.")

    async def play_audio_async(self, file_path):
        """
        Parameters:
        file_path (str): path to the audio file
        """
        print(f"Playing file with asynchronously with pygame: {file_path}")
        if not pygame.mixer.get_init(): # Reinitialize mixer if needed
            pygame.mixer.init(frequency=48000, buffer=1024) 
        pygame_sound = pygame.mixer.Sound(file_path) 
        pygame_sound.play()

        # Calculate length of WAV file
        with wave.open(file_path, 'rb') as wav_file:
            frames = wav_file.getnframes()
            rate = wav_file.getframerate()
            file_length = frames / float(rate)

        # We must use asyncio.sleep() here because the normal time.sleep() will block the thread, even if it's in an async function
        await asyncio.sleep(file_length)


# TESTS
if __name__ == '__main__':
    audio_manager = AudioManager()
    WAV_FILEPATH = "../media/scream_v2.wav"

    if not os.path.exists(WAV_FILEPATH):
        exit("Missing test audio")
    
    # WAV Test
    audio_manager.play_audio(WAV_FILEPATH)
    print("Sleeping until next file")
    time.sleep(3)

    # # Lots of MP3s at once test
    # x = 10
    # while x > 0:
    #     audio_manager.play_audio(MP3_FILEPATH,False,False,False)
    #     time.sleep(0.1)
    #     x -= 1
    # print("Sleeping until next file")
    # time.sleep(3)

    # # Wav file tests
    # audio_manager.play_audio(WAV_FILEPATH)
    # print("Sleeping until next file")
    # time.sleep(3)

    # # Lots of WAVs at once test
    # x = 10
    # while x > 0:
    #     audio_manager.play_audio(WAV_FILEPATH,False,False,False)
    #     time.sleep(0.1)
    #     x -= 1
    # print("Sleeping until next file")
    # time.sleep(3)

    # Async tests
    async def async_audio_test():
        await audio_manager.play_audio_async(WAV_FILEPATH)
        time.sleep(1)
    print("Playing async audio")
    asyncio.run(async_audio_test())

    # Deleting file tests
    # audio_manager.play_audio(MP3_FILEPATH, True, True)
    # print("Sleeping until next file")
    # time.sleep(3)
    # audio_manager.play_audio(WAV_FILEPATH, True, True)
    # print("Sleeping until next file")
    # time.sleep(3)