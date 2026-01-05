#!/usr/bin/env python3
"""
Script to test and identify available audio devices on Raspberry Pi.
Run this on your Raspberry Pi to find the correct device name.
"""

import subprocess
import sys

def list_alsa_devices():
    """List all ALSA recording devices."""
    print("\n=== ALSA Recording Devices ===")
    try:
        result = subprocess.run(['arecord', '-L'], capture_output=True, text=True)
        if result.returncode == 0:
            print(result.stdout)
            return result.stdout
        else:
            print("Error running arecord -L")
            return None
    except FileNotFoundError:
        print("arecord not found. Make sure ALSA utils are installed: sudo apt-get install alsa-utils")
        return None

def list_pulse_devices():
    """List PulseAudio sources if available."""
    print("\n=== PulseAudio Sources ===")
    try:
        result = subprocess.run(['pactl', 'list', 'short', 'sources'], capture_output=True, text=True)
        if result.returncode == 0:
            print(result.stdout)
            return result.stdout
        else:
            print("PulseAudio not running or not available")
            return None
    except FileNotFoundError:
        print("pactl not found. PulseAudio may not be installed.")
        return None

def test_recording():
    """Test basic recording capability."""
    print("\n=== Testing Recording ===")
    print("Attempting to record 3 seconds of audio...")
    try:
        # Try to record using ALSA
        result = subprocess.run(
            ['arecord', '-d', '3', '-f', 'cd', '/tmp/test_recording.wav'],
            capture_output=True,
            text=True
        )
        if result.returncode == 0:
            print("✓ Recording successful!")
            print("Test file saved to: /tmp/test_recording.wav")
            return True
        else:
            print("✗ Recording failed!")
            print(f"Error: {result.stderr}")
            return False
    except Exception as e:
        print(f"✗ Recording test failed: {e}")
        return False

def suggest_device_names(alsa_output):
    """Suggest device names for Azure Speech SDK."""
    print("\n=== Suggested Device Names for Azure Speech SDK ===")
    
    if not alsa_output:
        print("No ALSA devices found to suggest.")
        return
    
    # Common device patterns
    suggestions = []
    
    # Check for USB devices
    if 'USB' in alsa_output or 'usb' in alsa_output:
        suggestions.append("hw:CARD=Device,DEV=0")
        suggestions.append("plughw:CARD=Device,DEV=0")
    
    # Check for default devices
    if 'default' in alsa_output:
        suggestions.append("default")
        suggestions.append("plughw:0,0")
        suggestions.append("hw:0,0")
    
    # Check for sysdefault
    if 'sysdefault' in alsa_output:
        suggestions.append("sysdefault")
    
    if suggestions:
        print("\nTry these device names in your code:")
        for i, device in enumerate(suggestions, 1):
            print(f"  {i}. '{device}'")
    else:
        print("Could not suggest specific devices. Check the ALSA output above.")
    
    print("\nExample usage in chatgpt_character.py:")
    print("  mic_result = speechtotext_manager.speechtotext_from_mic_continuous(device_name='plughw:0,0')")

def main():
    print("="*60)
    print("Audio Device Diagnostic Tool for Raspberry Pi")
    print("="*60)
    
    alsa_output = list_alsa_devices()
    pulse_output = list_pulse_devices()
    test_recording()
    suggest_device_names(alsa_output)
    
    print("\n" + "="*60)
    print("Additional troubleshooting steps:")
    print("="*60)
    print("1. Check if your user is in the 'audio' group:")
    print("   groups $USER")
    print("   If not, add it: sudo usermod -a -G audio $USER")
    print("   Then log out and back in.")
    print()
    print("2. Check microphone volume:")
    print("   alsamixer")
    print("   (Press F4 for capture devices, use arrow keys to adjust)")
    print()
    print("3. Test microphone with arecord:")
    print("   arecord -d 5 -f cd test.wav")
    print("   aplay test.wav")
    print()
    print("4. Check if PulseAudio is needed:")
    print("   If you need PulseAudio, start it with: pulseaudio --start")
    print()

if __name__ == '__main__':
    main()
