from elevenlabs.client import ElevenLabs
from elevenlabs.play import play, save
import time
import os
import soundfile as sf
import tempfile

import dotenv

# Load environment variables from .env file
dotenv.load_dotenv()

api_key = os.getenv('ELEVENLABS_API_KEY')
if not api_key:
  exit("Ooops! You forgot to set ELEVENLABS_API_KEY in your environment!")

class ElevenLabsManager:

    def __init__(self):
        self.client = ElevenLabs(api_key=api_key)

    # Convert text to speech, then save it to file. Returns the file path
    def text_to_audio(self, input_text, voice_id="17emZEdpFxzVxRKIMpMN", save_as_wave=True, subdirectory=""):
        audio_saved = self.client.text_to_speech.convert(
          text=input_text,
          voice_id=voice_id,
          model_id="eleven_flash_v2"
        )
        file_name = f"___Msg{str(hash(input_text))}.wav"
        tts_file = os.path.join(os.path.abspath(os.curdir), subdirectory, file_name)
        
        # Save to temporary file first, then convert to proper PCM format for I2S DAC
        temp_fd, temp_path = tempfile.mkstemp(suffix='.wav')
        os.close(temp_fd)
        try:
            save(audio_saved, temp_path)
            # Convert to PCM 16-bit, 48kHz stereo format for clean playback on I2S DAC
            data, samplerate = sf.read(temp_path)
            # Resample to 48kHz if needed
            if samplerate != 48000:
                from scipy import signal
                number_of_samples = round(len(data) * float(48000) / samplerate)
                data = signal.resample(data, number_of_samples)
                samplerate = 48000
            # Ensure stereo
            if len(data.shape) == 1:
                # Convert mono to stereo by duplicating the channel
                import numpy as np
                data = np.column_stack((data, data))
            sf.write(tts_file, data, samplerate, subtype='PCM_16')
            os.remove(temp_path)
        except Exception as e:
            # If conversion fails, just use the original file
            print(f"Warning: Could not convert to PCM format: {e}")
            save(audio_saved, tts_file)
            if os.path.exists(temp_path):
                os.remove(temp_path)
        
        return tts_file

    # Convert text to speech, then play it out loud
    def text_to_audio_played(self, input_text, voice_id="17emZEdpFxzVxRKIMpMN"):
        audio = self.client.text_to_speech.convert(
          text=input_text,
          voice_id=voice_id,
          model_id="eleven_flash_v2"
        )
        play(audio)

    # Convert text to speech, then stream it out loud (don't need to wait for full speech to finish)
    def text_to_audio_streamed(self, input_text, voice_id="17emZEdpFxzVxRKIMpMN"):
        audio_stream = self.client.text_to_speech.stream(
          voice_id=voice_id,
          text=input_text,
          model_id="eleven_flash_v2"
        )
        play(audio_stream)


if __name__ == '__main__':
    elevenlabs_manager = ElevenLabsManager()

    elevenlabs_manager.text_to_audio_streamed("This is my streamed test audio, I'm so much cooler than played")
    time.sleep(2)
    elevenlabs_manager.text_to_audio_played("This is my played test audio, helo hello")
    time.sleep(2)
    file_path = elevenlabs_manager.text_to_audio("This is my saved test audio, please make me beautiful")
    print("Finished with all tests")

    time.sleep(30)