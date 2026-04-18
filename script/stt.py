import sounddevice as sd
import vosk
import json

model = vosk.Model("models/vosk-model-small-fr-0.22")
rec = vosk.KaldiRecognizer(model, 16000)

print("J'écoute... (CTRL + C pour arrêter)")

with sd.RawInputStream(samplerate=16000, blocksize=8000, dtype='int16', channels=1) as stream:
	while True:
		data, _ = stream.read(8000)
		if rec.AcceptWaveform(bytes(data)):
			result = json.loads(rec.Result())
			if result.get("text"):
				print("Tu as dis:", result["text"])
				
