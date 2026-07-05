import cv2
import numpy as np
import json
from cv2 import ximgproc

# -----------------------------
# 1. READ IMAGE (grayscale)
# -----------------------------
img = cv2.imread("img.png", 0)

# -----------------------------
# 2. DOWNSCALE IMAGE
# -----------------------------
scale = 0.25

img = cv2.resize(
    img,
    None,
    fx=scale,
    fy=scale,
    interpolation=cv2.INTER_AREA
)

# -----------------------------
# 3. THRESHOLD
# -----------------------------
_, binary = cv2.threshold(
    img,
    80,
    255,
    cv2.THRESH_BINARY_INV
)

# -----------------------------
# 4. SKELETONIZATION
# -----------------------------
skeleton = ximgproc.thinning(binary)

# -----------------------------
# 5. COORDINATES
# -----------------------------
ys, xs = np.where(skeleton > 0)
coordinates = [{"x": int(x), "y": int(y)} for x, y in zip(xs, ys)]

# -----------------------------
# 6. SAVE TO JSON
# -----------------------------
output = {
    "image_size": {
        "width": int(img.shape[1]),
        "height": int(img.shape[0])
    },
    "scale": scale,
    "num_points": len(coordinates),
    "points": coordinates
}

with open("coords.json", "w") as f:
    json.dump(output, f, indent=4)

# -----------------------------
# 7. VISUALIZE IMAGE
# -----------------------------

# show skeleton (not original image)
cv2.imshow("Skeleton", skeleton)
cv2.imshow("Binary", binary)

cv2.waitKey(0)
cv2.destroyAllWindows()




# import cv2
# import numpy as np
# import json

# # -----------------------------
# # 1. LOAD JSON
# # -----------------------------
# with open("coords.json", "r") as f:
#     data = json.load(f)

# points = data["points"]
# h = data["image_size"]["height"]
# w = data["image_size"]["width"]

# # -----------------------------
# # 2. CREATE WHITE CANVAS
# # -----------------------------
# canvas = np.ones((h, w), dtype=np.uint8) * 255  # white image

# # -----------------------------
# # 3. DRAW POINTS
# # -----------------------------
# for p in points:
#     x = p["x"]
#     y = p["y"]

#     # safety check
#     if 0 <= x < w and 0 <= y < h:
#         canvas[y, x] = 0  # black pixel

# # -----------------------------
# # 4. SHOW RESULT
# # -----------------------------
# cv2.imshow("Reconstructed Points", canvas)
# cv2.waitKey(0)
# cv2.destroyAllWindows()

# # optional save
# cv2.imwrite("reconstructed.png", canvas)