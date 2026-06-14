import sounddevice as sd
import soundfile as sf
import vosk
import json
import numpy as np
from pathlib import Path
import urllib.request

BASE = Path(__file__).parent.parent
MODEL_STT = str(BASE / "models/vosk-model-small-fr-0.22")
MODEL_TTS = str(BASE / "models/fr/fr_FR/upmc/medium/fr_FR-upmc-medium.onnx")
WAKE_WORD = "sur la plage deux mille treize"
SAMPLERATE = 16000
BLOCKSIZE = 8000

model = vosk.Model(MODEL_STT)
rec_wake = vosk.KaldiRecognizer(model, SAMPLERATE)
rec_question = vosk.KaldiRecognizer(model, SAMPLERATE)

OLLAMA_URL = "http://192.168.100.205:11434"
OLLAMA_MODEL = "mistral"

def is_server_available():
    try:
        urllib.request.urlopen(OLLAMA_URL + "/api/tags", timeout=2)
        return True
    except:
        return False

def ask_ollama(question):
    import json
    data = json.dumps({
        "model": OLLAMA_MODEL,
        "prompt": question,
	"system": "Tu es PAVAD, un assistant vocal personnel. Tu réponds toujours en français, de façon concise en 2-3 phrases maximum. Tu es direct et utile.",
        "stream": False
    }).encode()
    req = urllib.request.Request(
        OLLAMA_URL + "/api/generate",
        data=data,
        headers={"Content-Type": "application/json"}
    )
    response = urllib.request.urlopen(req, timeout=120)
    result = json.loads(response.read())
    return result["response"]

def ask_local(question):
    # fallback — on branchera llama.cpp ici plus tard
    return "Je suis hors ligne, je ne peux pas répondre pour l'instant."

def ask(question):
    if is_server_available():
        print("🌐 Serveur disponible — ollama")
        return ask_ollama(question)
    else:
        print("📴 Hors ligne — fallback local")
        return ask_local(question)

def playsound(path):
	data, sr = sf.read(path)
	sd.play(data, sr)
	sd.wait()

def listen_question():
	print("Je vous écoute, de quoi voulez vous parlez?...")
	rec_question = vosk.KaldiRecognizer(model, SAMPLERATE)
	with sd.RawInputStream(samplerate=SAMPLERATE, blocksize=BLOCKSIZE, dtype='int16', channels=1) as stream:
		while True:
			data, _ = stream.read(BLOCKSIZE)
			if rec_question.AcceptWaveform(bytes(data)):
				result = json.loads(rec_question.Result())
				text = result.get("text", "")
				if text:
					return text

def speak(text):
	import subprocess, tempfile, os
	with tempfile.NamedTemporaryFile(suffix=".wav", delete=False) as f:
		tmp = f.name
	subprocess.run(
		["piper", "--model", MODEL_TTS, "--output_file", tmp],
		input=text.encode(),
		check=True,
		capture_output = True,
	)
	data, sr = sf.read(tmp)
	sd.play(data, sr)
	sd.wait()
	os.unlink(tmp)

print("Titre favoris de \"La Femme\"?...")

with sd.RawInputStream(samplerate=SAMPLERATE, blocksize=BLOCKSIZE, dtype='int16', channels=1) as stream:
	while True:
		data, _ = stream.read(BLOCKSIZE)
		if rec_wake.AcceptWaveform(bytes(data)):
			result = json.loads(rec_wake.Result())
			text = result.get("text", "")
			if WAKE_WORD in text.lower():
				print("Correct!")
				audio = listen_question()
				print("Moi: ", audio)
				if audio:
					reponse = ask(audio)
					print(f"Réponse : {reponse}")
					speak(reponse)

