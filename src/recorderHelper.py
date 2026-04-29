'''
Stole this code from GeeksForGeeks.com as a template
Need to think about how I want to manage user input for activating recording
Need to think about how I want to manage recording duration
Some sentences will be longer than others, I'll see how others have handled this and circle back
First things first, test...
'''

import sounddevice as sd
from scipy.io.wavfile import write
import wavio as wv
import os

def get_audio_sample():
    # Sampling frequency
    freq = 44100

    # Recording duration
    duration = -1

    #Find sample rate
    print(f'DEFAULT SAMPLE RATE SET AT: {sd.query_devices(0)['default_samplerate']}')

    #Find devices
    print(type(sd.query_devices()))
    print(sd.query_devices())

    # Start recorder with the given values 
    # of duration and sample frequency
    try:
        recording = sd.rec(int(duration * freq), samplerate=freq, channels=1)
    except sd.PortAudioError as e:
        print(f"No audio device could be found: {e}")

    # Record audio for the given number of seconds
    sd.wait()

    # This will convert the NumPy array to an audio
    # file with the given sampling frequency
    write(os.path.join("static", "speech", "recording0.wav"), freq, recording)

    return

get_audio_sample()