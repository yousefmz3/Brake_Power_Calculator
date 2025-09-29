import tkinter as tk
from tkinter import messagebox
from PIL import Image, ImageTk   # Pillow for images
import matplotlib.pyplot as plt
import numpy as np
import pygame   # ✅ for background music

# 🎵 Initialize pygame mixer
pygame.mixer.init()
pygame.mixer.music.load("sig.mp3")
pygame.mixer.music.queue("truck.mp3")   # <-- put your music file here
pygame.mixer.music.play()      
# Function to calculate brake power
def calculate_pb(mass, CR, CD, Av, rho, etaT, accel, alpha, speeds):
    g = 9.81
    Pb_values = []
    for Sv in speeds:
        FR = CR * mass * g * np.cos(alpha)
        FD = 0.5 * rho * (Sv**2) * CD * Av
        Fa = mass * accel
        FC = mass * g * np.sin(alpha)
        total_force = FR + FD + Fa + FC
        Pb = (1/etaT) * total_force * Sv
        Pb_values.append(Pb)
    return Pb_values

# Function for button click
def run_calculation():
    try:
        # Motor 1 inputs
        mass1 = float(entry_mass1.get())
        CR1 = float(entry_CR1.get())
        CD1 = float(entry_CD1.get())
        Av1 = float(entry_Av1.get())
        rho1 = float(entry_rho1.get())
        etaT1 = float(entry_etaT1.get())
        accel1 = float(entry_accel1.get())
        alpha1 = float(entry_alpha1.get()) * np.pi/180  

        # Motor 2 inputs
        mass2 = float(entry_mass2.get())
        CR2 = float(entry_CR2.get())
        CD2 = float(entry_CD2.get())
        Av2 = float(entry_Av2.get())
        rho2 = float(entry_rho2.get())
        etaT2 = float(entry_etaT2.get())
        accel2 = float(entry_accel2.get())
        alpha2 = float(entry_alpha2.get()) * np.pi/180  

        speeds = np.linspace(1, 40, 100)

        Pb1 = calculate_pb(mass1, CR1, CD1, Av1, rho1, etaT1, accel1, alpha1, speeds)
        Pb2 = calculate_pb(mass2, CR2, CD2, Av2, rho2, etaT2, accel2, alpha2, speeds)

        plt.figure(figsize=(8,5))
        plt.plot(speeds, Pb1, label="Vehicle 1", linewidth=2)
        plt.plot(speeds, Pb2, label="Vehicle 2", linewidth=2)
        plt.xlabel("Speed (m/s)")
        plt.ylabel("Brake Power (W)")
        plt.title("Brake Power Comparison")
        plt.legend()
        plt.grid(True)
        plt.show()
        messagebox.showinfo("thank you", "Thank you for using my program! \n\n Supervised by Dr. Ramy Rafaat")

    except Exception as e:
        messagebox.showerror("Error", f"Invalid input: {e}")


# --- GUI with Scrollable Frame ---
root = tk.Tk()
root.title("Brake Power Calculator By Yousef Medhat")
root.geometry("900x700")
root.configure(bg="#ff600c")

# Title
title_label = tk.Label(root, text="Brake Power Comparison Tool",
                       font=("Helvetica", 18, "bold"), bg="#ff600c", fg="white")
title_label.pack(pady=15)

# Load background image (original high resolution)
bg_image_orig = Image.open("p5.png")   
#bg_photo = ImageTk.PhotoImage(bg_image_orig)  # will be updated dynamically

# Canvas + Scrollbar
canvas = tk.Canvas(root, highlightthickness=0)
scrollbar = tk.Scrollbar(root, orient="vertical", command=canvas.yview)

# Place background image (dummy first)
canvas_bg = canvas.create_image(0, 0, anchor="nw")

# Function to resize background image proportionally (cover effect)
def resize_bg(event):
    global bg_photo
    canvas_w, canvas_h = event.width, event.height
    img_w, img_h = bg_image_orig.size

    # Calculate scale to cover canvas
    scale = max(canvas_w / img_w, canvas_h / img_h)
    new_w, new_h = int(img_w * scale), int(img_h * scale)

    resized = bg_image_orig.resize((new_w, new_h), Image.LANCZOS)

    # Crop if larger than canvas (center crop)
    left = (new_w - canvas_w) // 2 if new_w > canvas_w else 0
    top = (new_h - canvas_h) // 2 if new_h > canvas_h else 0
    right = left + canvas_w
    bottom = top + canvas_h
    resized = resized.crop((left, top, right, bottom))

    bg_photo = ImageTk.PhotoImage(resized)
    canvas.itemconfig(canvas_bg, image=bg_photo)
    canvas.bg_photo = bg_photo  # prevent garbage collection

# Bind resize event
canvas.bind("<Configure>", resize_bg)

scrollable_frame = tk.Frame(canvas, bg="#ffffff")
scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(scrollregion=canvas.bbox("all"))
)

canvas.create_window((0, 0), window=scrollable_frame, anchor="n")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

# Use grid for centering frames
scrollable_frame.grid_columnconfigure(0, weight=1)

# --- Vehicle Frames ---
frame1 = tk.LabelFrame(scrollable_frame, text=" Vehicle 1 Parameters ", font=("Arial", 12, "bold"),
                       bg="#ecf0f1", padx=15, pady=10, fg="#ff600c",
                       bd=3, relief="ridge", width=500, height=350, labelanchor="n")
frame1.grid(row=0, column=0, pady=15, padx=20, sticky="n")

frame2 = tk.LabelFrame(scrollable_frame, text=" Vehicle 2 Parameters ", font=("Arial", 12, "bold"),
                       bg="#ecf0f1", padx=15, pady=10, fg="#ff600c",
                       bd=3, relief="ridge", width=500, height=350, labelanchor="n")
frame2.grid(row=1, column=0, pady=15, padx=20, sticky="n")

# Function to create labeled entry (centered and wide)
def create_entry(frame, text):
    lbl = tk.Label(frame, text=text, bg="#ecf0f1", fg="#000000", anchor="center")
    lbl.pack(pady=2)
    entry = tk.Entry(frame, font=("Arial", 12), width=40, justify="center")  # wider
    entry.pack(pady=2)
    return entry

# 1 entries
entry_mass1 = create_entry(frame1, "Mass (kg)")
entry_CR1 = create_entry(frame1, "Rolling Resistance CR")
entry_CD1 = create_entry(frame1, "Drag Coefficient CD")
entry_Av1 = create_entry(frame1, "Frontal Area (m²)")
entry_rho1 = create_entry(frame1, "Air Density ρ (kg/m³)")
entry_etaT1 = create_entry(frame1, "Transmission Efficiency ηT")
entry_accel1 = create_entry(frame1, "Acceleration (m/s²)")
entry_alpha1 = create_entry(frame1, "Slope Angle α (degrees)")

# 2 entries
entry_mass2 = create_entry(frame2, "Mass (kg)")
entry_CR2 = create_entry(frame2, "Rolling Resistance CR")
entry_CD2 = create_entry(frame2, "Drag Coefficient CD")
entry_Av2 = create_entry(frame2, "Frontal Area (m²)")
entry_rho2 = create_entry(frame2, "Air Density ρ (kg/m³)")
entry_etaT2 = create_entry(frame2, "Transmission Efficiency ηT")
entry_accel2 = create_entry(frame2, "Acceleration (m/s²)")
entry_alpha2 = create_entry(frame2, "Slope Angle α (degrees)")

# Styled wide centered button
def on_enter(e): btn.config(bg="#ffffff", fg="black")
def on_leave(e): btn.config(bg="#ff9055", fg="white")

btn = tk.Button(scrollable_frame, text="⚡ Calculate & Compare", command=run_calculation,
                font=("Arial", 13, "bold"), bg="#ff600c", fg="white",
                relief="raised", bd=4, height=2, width=30)
btn.grid(row=2, column=0, pady=25)

btn.bind("<Enter>", on_enter)
btn.bind("<Leave>", on_leave)

# Enable mousewheel scrolling
def _on_mousewheel(event):
    canvas.yview_scroll(int(-1*(event.delta/120)), "units")

canvas.bind_all("<MouseWheel>", _on_mousewheel)

root.mainloop()
