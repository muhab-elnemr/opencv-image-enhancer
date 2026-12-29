# OpenCV image enhancer

A small desktop image editor written in Python with OpenCV, NumPy and Tkinter. It opens an image, applies adjustments and saves the result. It was a university "Vision Project" assignment.

There are two versions of the tool here:

- `image_editor_v2.py` - the fuller version. Sliders for blur, contrast and sharpen that update the preview as you move them, buttons for negative, grayscale and Sobel X / Sobel Y edge filters, and Load, Save and Reset.
- `image.py` - the first version. It measures the brightness and contrast of the loaded image and applies one fixed correction automatically (a simple rule-based "auto enhance"), with Load, Auto Enhance and Save buttons.

`image_ai_enhancer.py` is a command-line script from an earlier experiment: it asks for an image number and one of four fixed adjustments (high or low contrast, high or low brightness) and shows the original and the result in two OpenCV windows. The folder path at the top of the file is a placeholder from the original machine and needs changing before it runs.

## Requirements

Python 3 with `opencv-python`, `numpy`, `Pillow` and Tkinter (Tkinter ships with the standard Python installer on Windows).

```
pip install opencv-python numpy pillow
```

## Running

```
python image_editor_v2.py
```

```
python image.py
```

`samples/` holds the test images that came with the project.
