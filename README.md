# <h1 align="center">WORK IN PROGRESS</h1>

# PAVAD — Personal Agent Voice Activated Device

> A fully offline, portable, open-source voice assistant running on Raspberry Pi 5.  
> No cloud. No Google. No Amazon. Just you and the Pi.

---

## What is this

PAVAD is a personal side project — a voice assistant that runs entirely on a Raspberry Pi 5, no internet connection required.

You talk. It understands. It answers. Everything stays on the device.

**Target use cases:**
- Quick calculations in the field (concrete, materials, conversions)
- Offline conversational assistant
- Foundation for a future rugged portable device (construction site, hiking, kids)

---

## Tech stack

| Component | Technology |
|-----------|------------|
| Hardware | Raspberry Pi 5 4GB |
| OS | Raspberry Pi OS Lite 64-bit |
| Language | Python 3.11+ |
| Wake word | Vosk (keyword detection) |
| STT | Vosk `vosk-model-small-fr-0.22` |
| LLM | llama.cpp + Qwen2.5 1.5B Q4_K_M |
| TTS | Piper `fr_FR-upmc-medium` |
| Audio | Bluetooth / USB-C headset |
| Memory | SQLite3 *(coming soon)* |

---

## Architecture

```
Listening continuously
        │
        ▼
  Wake word detected?  ──No──▶ keep listening
        │
       Yes
        │
        ▼
  Record the question
  (until natural silence)
        │
        ▼
  STT — Vosk transcribes
        │
        ▼
  LLM — Qwen2.5 responds
        │
        ▼
  TTS — Piper synthesizes
        │
        ▼
  Audio played in headset
        │
        ▼
  Back to listening
```

---

## Project structure

```
PAVAD/
├── script/
│   ├── main.py          # main pipeline
│   ├── stt.py           # standalone Vosk transcription
│   ├── tts.py           # standalone Piper synthesis
│   └── ptt.py           # wake word detection
├── models/              # STT, TTS, LLM models (not versioned)
├── assets/              # sounds, static files
├── config/              # user profile YAML (coming soon)
├── logs/                # JSON logs (coming soon)
├── docs/
│   ├── architecture.md
│   └── latency.md
├── requirements.txt
└── README.md
```

---

## Installation

### Prerequisites

- Raspberry Pi 5 (4GB minimum)
- Raspberry Pi OS Lite 64-bit
- Headset with microphone (Bluetooth or USB-C)
- Python 3.11+

### 1. Clone the repo

```bash
git clone https://github.com/paulmirzayantz/PAVAD-Personal-Agent-Voice-Activated-Device.git
cd PAVAD-Personal-Agent-Voice-Activated-Device
```

### 2. Install system dependencies

```bash
sudo apt update && sudo apt upgrade -y
sudo apt install python3-pip python3-venv ffmpeg portaudio19-dev \
                 pulseaudio pulseaudio-module-bluetooth git -y
```

### 3. Create Python environment

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
```

### 4. Download models

```bash
# Vosk STT model (French)
python3 -c "
from huggingface_hub import hf_hub_download
hf_hub_download(repo_id='alphacep/vosk-model-fr', filename='vosk-model-small-fr-0.22.zip', local_dir='models')
"

# Piper TTS model
python3 -c "
from huggingface_hub import hf_hub_download
hf_hub_download(repo_id='rhasspy/piper-voices', filename='fr/fr_FR/upmc/medium/fr_FR-upmc-medium.onnx', local_dir='models')
hf_hub_download(repo_id='rhasspy/piper-voices', filename='fr/fr_FR/upmc/medium/fr_FR-upmc-medium.onnx.json', local_dir='models')
"

# Qwen2.5 LLM model
python3 -c "
from huggingface_hub import hf_hub_download
hf_hub_download(repo_id='Qwen/Qwen2.5-1.5B-Instruct-GGUF', filename='qwen2.5-1.5b-instruct-q4_k_m.gguf', local_dir='models')
"
```

### 5. Build llama.cpp

```bash
cd ~
git clone https://github.com/ggerganov/llama.cpp
cd llama.cpp
make -j4
```

### 6. Run PAVAD

```bash
cd ~/PAVAD-Personal-Agent-Voice-Activated-Device
source venv/bin/activate
python3 script/main.py
```

---

## Configuration

Set your wake word in `script/main.py`:

```python
WAKE_WORD = "your_word"  # any word Vosk recognizes reliably
```

---

## Roadmap

- [x] Wake word detection via Vosk
- [x] Offline STT with Vosk
- [x] Offline TTS with Piper
- [x] Full wake word → question → voice response pipeline
- [ ] Local LLM with llama.cpp + Qwen2.5
- [ ] Conversational memory with SQLite
- [ ] User profiles via YAML
- [ ] Calculation modules (concrete, materials)
- [ ] Auto-start with systemd
- [ ] LoRa Meshtastic mesh for emergency alerts
- [ ] Physical rugged enclosure

---

## Hardware

| Component | Details |
|-----------|---------|
| SBC | Raspberry Pi 5 4GB |
| Audio | Bluetooth headset with integrated mic |
| Power | Official Raspberry Pi 27W USB-C |
| Storage | MicroSD 32GB Class A2 |

---

## Measured latency on Pi 5 4GB (no AI Kit)

| Step | Latency |
|------|---------|
| Vosk STT small FR | ~1s |
| Piper TTS upmc medium | ~1.5s |
| Qwen2.5 1.5B Q4 LLM | TBD |

---

## License

MIT — do whatever you want with it.

---

*Personal project in progress.*
