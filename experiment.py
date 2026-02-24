import tkinter as tk
from PIL import Image, ImageTk
import random

# Function to roll dice
def roll_dice():
    dice_number = random.randint(1, 6)
    dice_image = dice_images[dice_number - 1]  # list index 0–5
    result_label.config(image=dice_image)
    result_label.image = dice_image  # keep reference

# Create main window
root = tk.Tk()
root.title("🎲 Fancy Dice Roller 🎲")
root.geometry("300x350")

# Load dice images
dice_images = []
for i in range(1, 7):
    img = Image.open(f"dice{i}.png")
    img = img.resize((100, 100))  # adjust size
    img_tk = ImageTk.PhotoImage(img)
    dice_images.append(img_tk)

# Welcome label
welcome_label = tk.Label(root, text="🎲 Roll the Dice!", font=("Arial", 16))
welcome_label.pack(pady=10)

# Result label (dice image will appear here)
result_label = tk.Label(root)
result_label.pack(pady=20)

# Roll button
roll_button = tk.Button(root, text="Roll Dice", command=roll_dice, font=("Arial", 14), bg="green", fg="white")
roll_button.pack(pady=10)

# Exit button
exit_button = tk.Button(root, text="Exit", command=root.destroy, font=("Arial", 12), bg="red", fg="white")
exit_button.pack(pady=5)

root.main pi