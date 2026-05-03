import sounddevice as sd
import vosk
import json

WAKE_WORD = "dis pas vad"

model = vosk.Model("models/vosk-model-small-fr-0.22")
rec = vosk.KaldiRecognizer(model, 16000)

print(f"En attente du mot d'activation : '{WAKE_WORD}'...")

with sd.RawInputStream(samplerate=16000, blocksize=4000, dtype='int16', channels=1) as stream:
	while True:
		data, _ = stream.read(4000)
		if rec.AcceptWaveform(bytes(data)):
			result = json.loads(rec.Result())
			text = result.get("text","")
			print("Entendu: \n", text)
			if WAKE_WORD in text.lower():
				print("Mot détecté - assistant actif !")
