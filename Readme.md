# Sound & Audio Experiments

A collection of fun, lightweight Python side projects revolving around microphone inputs, speaker outputs, signal modification, and live audio visualization.

## 🚀 Projects Included

- **ANC for Headphones:** A live audio waveform visualizer built with Python that captures microphone input and maps it in real time using Millisecond time-scaling.(Soon)
- **Live Audio Visualizer:** High-refresh-rate graph visualizers to inspect sound amplitudes, waveforms, and frequencies.
- **Phase-Inversion Testing:** Experimental scripts exploring active cancellation logic by mirroring incoming sound wave phases.(Soon)

## 🛠️ Tech Stack & Dependencies

These projects are built using Python 3 and rely on the following libraries:

- **NumPy:** For high-performance audio data arrays and mathematical handling.
- **SoundDevice (PortAudio):** For seamless microphone streaming and cross-platform hardware recording.
- **Matplotlib:** For rendering fluid, real-time GUI data plotting animations.

## 📥 Installation & Setup

1. **Create and activate a virtual environment:**

   ```bash
   python3 -m venv .venv
   source .venv/bin/activate
   ```

2. **Install the required packages:**

   ```bash
   pip install numpy sounddevice matplotlib
   ```

3. **Linux / Chromebook Users (Prerequisite):**
   If you are running this inside a Linux container (e.g., Crostini on ChromeOS), make sure to install the system-level audio library and toggle on your Chromebook's microphone permission for Linux:
   ```bash
   sudo apt update && sudo apt install libportaudio2
   ```

## 🎮 How to Run

To run the main visualizer script, execute:

```bash
python "Sound Visualizer/main.py"
```

_💡 **Tip:** While the graph window is focused, press the **SPACEBAR** to instantly freeze and unfreeze the graph_
