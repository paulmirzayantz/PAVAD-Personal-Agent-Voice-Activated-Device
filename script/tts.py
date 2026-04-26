import subprocess
import sounddevice as sd
import soundfile as sf
import tempfile
import os

MODEL = "/home/doc/Code/PAVAD-Personal-Agent-Voice-Activated-Device-/models/fr/fr_FR/upmc/medium/fr_FR-upmc-medium.onnx"

def speak(text):
	with tempfile.NamedTemporaryFile(suffix='.wav', delete=False) as f:
		tmp = f.name
	subprocess.run(
		["piper", "--model", MODEL, "--output_file", tmp],
		input=text.encode(),
		check=True
	)
	data, samplerate = sf.read(tmp)
	sd.play(data, samplerate)
	sd.wait()
	os.unlink(tmp)

if __name__ == "__main__":
	speak("Bonjour, je m'appelle PAVAD votre assistant vocal par intelligence artificielle! Hâte que nous puissions travailler ensemble!") 
