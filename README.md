# Rice Grain Detector & Counter

A lightweight Python script using **OpenCV** and **NumPy** to segment, isolate, and count individual grains of rice from an image. 

This project demonstrates practical computer vision techniques, specifically leveraging **color channel isolation** instead of standard grayscale conversion to handle tricky background contrasts perfectly.

---

## 🚀 How It Works

Standard grayscale conversions often merge bright colored backgrounds with foreground objects. This pipeline elegantly bypasses that issue:

1. **Channel Splitting:** The script extracts the **Blue channel**. Because a solid red background contains virtually no blue light, extracting this channel turns the background pitch black while keeping the white rice grains bright.
2. **Binary Thresholding:** Converts the isolated blue channel into a clean black-and-white mask.
3. **Morphological Cleanup:** Uses an `OPENING` operation (erosion followed by dilation) to scrub away microscopic background noise.
4. **Contour Analysis & Size Filtering:** Detects external contours and filters out accidental dust particles based on pixel area.
5. **Dynamic Scaling:** Automatically resizes the display windows using area interpolation so giant images fit cleanly on standard screen resolutions.

---

## 🛠️ Prerequisites & Installation

Make sure you have Python installed, then install the required dependencies:

```bash
pip install opencv-python numpy
