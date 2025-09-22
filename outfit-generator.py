import random
from typing import List, Dict
import tkinter as tk


#
def start_outfit_quiz():
    welcome_label.config(text="Let's start the quiz!")

    # This create the main window
root = tk.Tk()
root.title("Style Assistant")
root.geometry("800x600")
# adding background image
bg_photo = tk.PhotoImage(file="background.png")
bg_label = tk.Label(root, image=bg_photo)
bg_label.place(x=0, y=0, relwidth=1, relheight=1)  # stretch across the window

    # This adds the welcome label 
welcome_label = tk.Label(root, text="Welcome to the Style Assistant!", font=("Times New Roman", 24), bg="white", fg="black")
welcome_label.pack(pady=50)

# Add a start button
start_button = tk.Button(root, text="Start Quiz", font=("Times New Roman", 24), command=start_outfit_quiz)
start_button.pack()

root.mainloop()