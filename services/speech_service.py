# services/speech_service.py
#responsavel pela conversao de texto para fala
from gtts import gTTS
import os
import platform

class SpeechService:
    def speak(self, text, filename="output.mp3"):
        # Gera o áudio a partir do texto
        tts = gTTS(text=text, lang='pt-br')
        tts.save(filename)

        # Reproduz o som dependendo do sistema operacional
        sistema = platform.system()
        if sistema == "Windows":
            os.system(f'start {filename}')
        elif sistema == "Darwin":  # macOS
            os.system(f'open {filename}')
        else:  # Linux
            os.system(f'xdg-open {filename}')
