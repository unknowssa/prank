import tkinter as tk
import random

# ---------- Silly "warning" messages (obviously a joke) ----------
FAKE_MESSAGES = [
    "🚨 ALERT: Your computer has caught the GIGGLES virus! 🚨",
    "WARNING: 99% of your RAM has been replaced with tacos.",
    "ERROR 404: Seriousness not found.",
    "Your CPU is now running entirely on vibes.",
    "SYSTEM NOTICE: All your files have been converted to cat memes.",
    "ALERT: Excessive awesomeness detected in this device.",
]

root = tk.Tk()
root.title("System Warning")
root.configure(bg="#ff0000")
root.geometry("420x260")
root.resizable(False, False)

# Blinking emoji header
header = tk.Label(root, text="⚠️ SYSTEM ALERT ⚠️", font=("Impact", 26, "bold"), bg="#ff0000", fg="yellow")
header.pack(pady=(20, 10))

message_label = tk.Label(
    root, text=random.choice(FAKE_MESSAGES), font=("Comic Sans MS", 13, "bold"),
    bg="#ff0000", fg="white", wraplength=380, justify="center"
)
message_label.pack(pady=10, padx=10)

joke_note = tk.Label(
    root, text="(Relax — this is just a prank. Nothing is actually wrong!)",
    font=("Segoe UI", 9, "italic"), bg="#ff0000", fg="white"
)
joke_note.pack(pady=(0, 10))

# Blinking header effect
def blink():
    current = header.cget("fg")
    header.config(fg="white" if current == "yellow" else "yellow")
    root.after(400, blink)

blink()

# Always-working close button
close_btn = tk.Button(
    root, text="Close (Everything is Fine)", font=("Segoe UI", 11, "bold"),
    bg="black", fg="white", command=root.destroy
)
close_btn.pack(pady=10, ipadx=10, ipady=5)

# Auto-close after 15 seconds, just in case
root.after(15000, root.destroy)

root.mainloop()