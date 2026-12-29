import cv2
import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk

def apply_blur(img, percent):
    sigma = (percent / 100) * 10
    if sigma < 0.01:
        return img.copy()
    return cv2.GaussianBlur(img, (0, 0), sigmaX=sigma, sigmaY=sigma)


def apply_contrast(img, percent):
    factor = (percent - 50) / 50
    return cv2.convertScaleAbs(img, alpha=1 + factor, beta=0)


def apply_sharpen(img, percent):
    if percent == 0:
        return img.copy()
    amount = percent / 100
    kernel = cv2.getGaussianKernel(9, 3)
    kernel = kernel @ kernel.T
    blurred = cv2.filter2D(img, -1, kernel)
    sharp = cv2.addWeighted(img, 1 + amount, blurred, -amount, 0)
    return sharp


def apply_negative(img):
    return 255 - img


def apply_grayscale(img):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    return cv2.cvtColor(g, cv2.COLOR_GRAY2BGR)


def apply_sobel_x(img):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    s = cv2.Sobel(g, cv2.CV_64F, 1, 0, ksize=3)
    s = cv2.convertScaleAbs(s)
    return cv2.cvtColor(s, cv2.COLOR_GRAY2BGR)


def apply_sobel_y(img):
    g = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    s = cv2.Sobel(g, cv2.CV_64F, 0, 1, ksize=3)
    s = cv2.convertScaleAbs(s)
    return cv2.cvtColor(s, cv2.COLOR_GRAY2BGR)

class ImageEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("Image Editor")

        self.root.geometry("1050x680")
        self.root.configure(bg="#2b2b2b")

        self.original = None
        self.processed = None

        self.display_frame = tk.Frame(root, bg="#1f1f1f", width=900, height=420)
        self.display_frame.pack(pady=10)
        self.display_frame.pack_propagate(False)

        self.image_label = tk.Label(self.display_frame, bg="#1f1f1f")
        self.image_label.pack(expand=True)

        btn_frame = tk.Frame(root, bg="#2b2b2b")
        btn_frame.pack(pady=10)

        self.make_btn(btn_frame, "Load Image", self.load_image).grid(row=0, column=0, padx=10)
        self.make_btn(btn_frame, "Save", self.save_image).grid(row=0, column=1, padx=10)
        self.make_btn(btn_frame, "Reset", self.reset_image).grid(row=0, column=2, padx=10)

        slider_frame = tk.LabelFrame(root, text="Adjustments", fg="white",
                                     bg="#2b2b2b", padx=10, pady=10,
                                     font=("Arial", 12))
        slider_frame.pack(pady=5)

        self.blur = tk.IntVar(value=0)
        self.contrast = tk.IntVar(value=50)
        self.sharpen = tk.IntVar(value=0)

        self.create_slider(slider_frame, "Blur", self.blur, 0)
        self.create_slider(slider_frame, "Contrast", self.contrast, 1)
        self.create_slider(slider_frame, "Sharpen", self.sharpen, 2)

        filter_frame = tk.LabelFrame(root, text="Filters", fg="white",
                                     bg="#2b2b2b", padx=10, pady=10,
                                     font=("Arial", 12))
        filter_frame.pack(pady=10)

        self.make_btn(filter_frame, "Negative", self.apply_negative_filter).grid(row=0, column=0, padx=10, pady=5)
        self.make_btn(filter_frame, "Grayscale", self.apply_grayscale_filter).grid(row=0, column=1, padx=10, pady=5)
        self.make_btn(filter_frame, "Sobel X", self.apply_sobel_x_filter).grid(row=0, column=2, padx=10, pady=5)
        self.make_btn(filter_frame, "Sobel Y", self.apply_sobel_y_filter).grid(row=0, column=3, padx=10, pady=5)

    def make_btn(self, parent, text, cmd):
        return tk.Button(parent, text=text, width=12, height=1,
                         command=cmd, bg="#3c3f41", fg="white",
                         activebackground="#5a5c5e", activeforeground="white",
                         font=("Arial", 11), bd=0)

    def create_slider(self, parent, text, variable, row):
        tk.Label(parent, text=text, fg="white", bg="#2b2b2b",
                 font=("Arial", 11)).grid(row=row, column=0, padx=10, pady=5, sticky="w")

        tk.Scale(parent, from_=0, to=100, orient="horizontal",
                 variable=variable, command=self.update_filters,
                 length=350, bg="#2b2b2b", fg="white",
                 highlightthickness=0, troughcolor="#3c3f41").grid(row=row, column=1, pady=5)

    def load_image(self):
        path = filedialog.askopenfilename(filetypes=[("Images", "*.jpg *.png *.jpeg")])
        if not path:
            return
        self.original = cv2.imread(path)
        self.processed = self.original.copy()
        self.display(self.processed)

    def save_image(self):
        if self.processed is None:
            return
        path = filedialog.asksaveasfilename(defaultextension=".jpg")
        if path:
            cv2.imwrite(path, self.processed)

    def reset_image(self):
        if self.original is None:
            return
        self.processed = self.original.copy()
        self.blur.set(0)
        self.contrast.set(50)
        self.sharpen.set(0)
        self.display(self.processed)

    def update_filters(self, *args):
        if self.original is None:
            return
        img = self.original.copy()
        img = apply_blur(img, self.blur.get())
        img = apply_contrast(img, self.contrast.get())
        img = apply_sharpen(img, self.sharpen.get())
        self.processed = img
        self.display(img)

    def apply_negative_filter(self):
        if self.processed is None: return
        self.processed = apply_negative(self.processed)
        self.display(self.processed)

    def apply_grayscale_filter(self):
        if self.processed is None: return
        self.processed = apply_grayscale(self.processed)
        self.display(self.processed)

    def apply_sobel_x_filter(self):
        if self.processed is None: return
        self.processed = apply_sobel_x(self.processed)
        self.display(self.processed)

    def apply_sobel_y_filter(self):
        if self.processed is None: return
        self.processed = apply_sobel_y(self.processed)
        self.display(self.processed)

    def display(self, img):
        max_w, max_h = 900, 420
        h, w = img.shape[:2]

        scale = min(max_w / w, max_h / h)
        new_w = int(w * scale)
        new_h = int(h * scale)

        resized = cv2.resize(img, (new_w, new_h))

        rgb = cv2.cvtColor(resized, cv2.COLOR_BGR2RGB)
        pil = Image.fromarray(rgb)
        tk_img = ImageTk.PhotoImage(pil)

        self.image_label.config(image=tk_img)
        self.image_label.image = tk_img


root = tk.Tk()
ImageEditor(root)
root.mainloop()
