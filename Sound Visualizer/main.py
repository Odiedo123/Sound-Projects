import numpy as np
import sounddevice as sd
import matplotlib.pyplot as plt
from matplotlib.animation import FuncAnimation

# Configurations
device = None       # Default audio input device
window_size = 1024  # Number of audio frames to display
sample_rate = 44100 # Standard sampling rate

# This block acts as a temporary ring buffer to share data safely between threads
audio_data = np.zeros((window_size, 1))
is_frozen = False   # Global flag to track freezing state

def audio_callback(indata, frames, time, status):
    """This runs on the background audio thread and copies live mic input."""
    global audio_data
    if status:
        print(status, flush=True)
    audio_data = indata.copy()

def on_press(event):
    """Listens for the spacebar key to toggle the freeze state."""
    global is_frozen
    if event.key == ' ':
        is_frozen = not is_frozen
        # Update title dynamically to reflect the current state
        if is_frozen:
            ax.set_title("ANC for Headphones [FROZEN]", fontsize=14, fontweight='bold', pad=15, color='red')
        else:
            ax.set_title("ANC for Headphones", fontsize=14, fontweight='bold', pad=15, color='black')
        fig.canvas.draw_idle()

# Create an array of time values in milliseconds for the X-axis
time_ms = (np.arange(window_size) / sample_rate) * 1000

# Setup the Matplotlib Plot using time_ms instead of raw numbers
fig, ax = plt.subplots()

# Connect the key press event listener to the canvas
fig.canvas.mpl_connect('key_press_event', on_press)

# Updated Line: Color set to Red ('#ff3333')
line, = ax.plot(time_ms, np.zeros(window_size), color='#ff3333', label='Incoming Wave')

# Updated Labels and Requested Title
ax.set_title("ANC for Headphones", fontsize=14, fontweight='bold', pad=15)
ax.set_xlabel("Time (Milliseconds)", fontsize=11, labelpad=10)
ax.set_ylabel("Amplitude", fontsize=11, labelpad=10)
ax.grid(True, linestyle='--', alpha=0.5)
ax.legend(loc='upper right')

# --- THE CORRECT FIX ---
# Set the horizontal limit to exactly the maximum calculated millisecond point (~23.2 ms)
ax.set_xlim(0, time_ms[-1])

# Fixed Vertical Scale Configuration
fixed_boundary = 0.009
ax.set_ylim(-fixed_boundary, fixed_boundary)
# ------------------------

def update_plot(frame):
    """This updates the line data on a completely fixed visual scale if not frozen."""
    global audio_data, is_frozen
    
    if not is_frozen:
        # Update the line data with your mono audio channel
        line.set_ydata(audio_data[:, 0])
        
    return line,

# Start the audio stream
stream = sd.InputStream(device=device, channels=1, samplerate=sample_rate, 
                        callback=audio_callback, blocksize=window_size)

with stream:
    # Changed blit to False to allow the title color and text modifications 
    # to update smoothly when you freeze the wave
    ani = FuncAnimation(fig, update_plot, interval=30, blit=False)
    print("Press SPACEBAR on the plot to freeze/unfreeze. Press Ctrl+C to stop.")
    plt.show()



#!To run the code just copy and paste: python "Sound Visualizer/main.py"
#!Note that the code is made for my chromebook.