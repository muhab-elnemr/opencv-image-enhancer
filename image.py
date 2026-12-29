import cv2
import numpy as np
import os
import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

selected_image = None
enhanced_image = None

# ----------- AUTO AI ENHANCEMENT -----------
def auto_enhance(img):
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    brightness = np.mean(gray)
    contrast = gray.std()  # contrast indicator

    # Conditions
    if brightness < 90:
        print("AI: Low brightness → Increasing brightness")
        return cv2.convertScaleAbs(img, alpha=1.0, beta=50)

    elif brightness > 160:
        print("AI: High brightness → Reducing brightness")
        return cv2.convertScaleAbs(img, alpha=1.0, beta=-50)

    elif contrast < 40:
        print("AI: Low contrast → Increasing contrast")
        return cv2.convertScaleAbs(img, alpha=1.4, beta=0)

    else:
        print("AI: Contrast high → Decreasing contrast a bit")
        return cv2.convertScaleAbs(img, alpha=0.7, beta=0)


# ----------- LOAD IMAGE -----------
def load_image():
    global selected_image

    file_path = filedialog.askopenfilename(
        filetypes=[
            ("Images", "*.jpg *.jpeg *.png *.bmp *.tiff"),
            ("All Files", "*.*")
        ]
    )
    if not file_path:
        return

    selected_image = cv2.imread(file_path)

    if selected_image is None:
        messagebox.showerror("Error", "Cannot load image.")
        return

    display_image(selected_image)


# ----------- DISPLAY IMAGE ON UI -----------
def display_image(img):
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)
    img_pil = Image.fromarray(img_rgb)
    img_pil = img_pil.resize((400, 300))
    img_tk = ImageTk.PhotoImage(img_pil)

    panel.config(image=img_tk)
    panel.image = img_tk


# ----------- APPLY AUTO ENHANCEMENT -----------
def apply_ai():
    global enhanced_image, selected_image

    if selected_image is None:
        messagebox.showwarning("Warning", "Load an image first.")
        return

    enhanced_image = auto_enhance(selected_image)
    display_image(enhanced_image)


# ----------- SAVE RESULT -----------
def save_result():
    if enhanced_image is None:
        messagebox.showwarning("Warning", "No enhanced image to save.")
        return

    save_path = filedialog.asksaveasfilename(
        defaultextension=".jpg",
        filetypes=[("JPEG", "*.jpg"), ("PNG", "*.png")]
    )

    if save_path:
        cv2.imwrite(save_path, enhanced_image)
        messagebox.showinfo("Saved", "Image saved successfully.")


# ----------- UI SETUP -----------
root = tk.Tk()
root.title("Simple AI Image Enhancer")
root.geometry("450x450")

panel = tk.Label(root)
panel.pack(pady=10)

btn_load = tk.Button(root, text="Load Image", width=20, command=load_image)
btn_load.pack(pady=5)

btn_ai = tk.Button(root, text="Auto Enhance (AI)", width=20, command=apply_ai)
btn_ai.pack(pady=5)

btn_save = tk.Button(root, text="Save Enhanced Image", width=20, command=save_result)
btn_save.pack(pady=5)

root.mainloop()