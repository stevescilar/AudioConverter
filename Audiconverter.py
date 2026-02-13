import os
import tkinter as tk
from tkinter import filedialog, messagebox
from pydub import AudioSegment

def convert_file():
    file_path = filedialog.askopenfilename(
        filetypes=[("MP3 Files", "*.mp3")]
    )

    if not file_path:
        return

    try:
        audio = AudioSegment.from_mp3(file_path)

        output_path = os.path.splitext(file_path)[0] + ".wav"
        audio.export(output_path, format="wav")

        messagebox.showinfo("Success", f"Converted successfully!\nSaved as:\n{output_path}")

    except Exception as e:
        messagebox.showerror("Error", str(e))


# Create main window
root = tk.Tk()
root.title("MP3 to WAV Converter")
root.geometry("400x200")
root.resizable(False, False)

# UI Elements
title = tk.Label(root, text="MP3 → WAV Converter", font=("Arial", 16, "bold"))
title.pack(pady=20)

convert_button = tk.Button(root, text="Select MP3 File", command=convert_file, width=20, height=2)
convert_button.pack(pady=10)

root.mainloop()
