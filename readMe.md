# 🎵 MP3 to WAV Converter

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://www.python.org/)
[![License](https://img.shields.io/badge/License-MIT-green)](LICENSE)
[![Platform](https://img.shields.io/badge/Platform-Linux%20%7C%20Windows%20%7C%20macOS-orange)](https://www.python.org/downloads/)

A **desktop GUI application** to convert MP3 audio files to WAV format using **Tkinter** and **pydub**. Easy, fast, and works across platforms.

---

## ⚡ Features

* Convert single MP3 files to WAV with one click.
* User-friendly **Tkinter GUI**.
* Automatically saves WAV in the same folder as the MP3.
* Works on **Linux**, **Windows**, and **macOS**.
* Optionally customize sample rate and channels for audio.

---

## 🛠️ Requirements

* Python 3.10+
* [pydub](https://github.com/jiaaro/pydub) Python library
* [ffmpeg](https://ffmpeg.org/) installed and accessible in PATH

---

### ✅ Install Dependencies

**1. Python libraries**

```bash
pip install pydub
```

**2. ffmpeg installation**

* **Ubuntu/Debian:**

```bash
sudo apt update
sudo apt install ffmpeg python3-tk
```

* **Windows:**

  1. Download [FFmpeg](https://ffmpeg.org/download.html).
  2. Add `ffmpeg/bin` folder to system **PATH**.

* **macOS:**

```bash
brew install ffmpeg
```

---

## 🚀 Usage

1. Clone or download the repository.
2. Run the converter:

```bash
python Audiconverter.py
```

3. Click **“Select MP3 File”**.
4. Pick your MP3.
5. The WAV will be created in the **same folder**.

---

## 🖼️ Screenshot

*(Optional: Insert a screenshot of your GUI here)*

---

## 🔧 Advanced Options

* Batch conversion of multiple MP3 files.
* Change output folder.
* Set WAV sample rate (16kHz, 44.1kHz).
* Convert to mono or stereo.

Example:

```python
audio = AudioSegment.from_mp3("input.mp3")
audio = audio.set_channels(1)
audio = audio.set_frame_rate(16000)
audio.export("output.wav", format="wav")
```

---

## 🖤 Optional: Create a Windows EXE Installer

1. Install **pyinstaller**:

```bash
pip install pyinstaller
```

2. Build the EXE:

```bash
pyinstaller --onefile --windowed Audiconverter.py
```

* `--onefile` → creates a single executable
* `--windowed` → hides the terminal window for GUI apps

3. Output EXE will be in `dist/Audiconverter.exe`.
4. Copy it to any folder and run — no Python needed on the target machine.

---

## ⚠️ Notes

* Make sure **ffmpeg** is installed and in system PATH.
* Ensure **tkinter** is available (`sudo apt install python3-tk` on Linux).
* Tested on **Ubuntu 24.04 LTS**, **Windows 11**, **macOS Ventura**.

---

## 📜 License

MIT License – free to use, modify, and distribute 🎉
