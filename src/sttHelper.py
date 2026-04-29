import whisper
import os
import re

path = os.path.join('static', 'speech')

def get_audio():
    model = whisper.load_model("base")

    testaudio = model.transcribe(path + "/foxaudio.mp3", fp16=False)

    audiotext = testaudio["text"]

    audiotext_clean = re.sub(r'[^\w\s]', '', audiotext)

    user_words = []
    for user_word in audiotext_clean.split():
        user_words.append(user_word)

    return user_words
