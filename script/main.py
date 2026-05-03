import sounddevice as sd
import soundfile as sf
import vosk
import json
import numpy as np
from pathlib import Path

BASE = Path(__file__).parent.parent
MODEL_STT = str(BASE / "models/vosk-model-small-fr-0.22")
MODEL_TTS = str(BASE / "models/fr/fr_FR/upmc/medium/fr_FR-upmc-medium.onnx")
WAKE_WORD = "sur la plage deux mille treize"
SAMPLERATE = 16000
BLOCKSIZE = 8000

model = vosk.Model(MODEL_STT)
rec_wake = vosk.KaldiRecognizer(model, SAMPLERATE)
rec_question = vosk.KaldiRecognizer(model, SAMPLERATE)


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
					speak(f"Tu as dis: {audio}")
