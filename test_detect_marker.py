import cv2
import os

# Load ArUco dictionary (OpenCV 4.7.0 compatible)
aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_5X5_1000)
parameters = cv2.aruco.DetectorParameters()  # for OpenCV < 4.7.0

# Path to the marker image
img_path = "aruco_jpgs/5x5_1000-0.jpg"

# Check if file exists
if not os.path.exists(img_path):
    print(f"❌ Image file not found: {img_path}")
    exit()

# Load and convert to grayscale
image = cv2.imread(img_path)
if image is None:
    print("❌ Failed to load image.")
    exit()

gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Resize (optional: if image is too small)
if min(gray.shape[:2]) < 200:
    scale = 400 / min(gray.shape[:2])
    image = cv2.resize(image, None, fx=scale, fy=scale)
    gray = cv2.cvtColor(image, cv2.COLOR_BGR2GRAY)

# Detect markers
corners, ids, _ = cv2.aruco.detectMarkers(gray, aruco_dict, parameters=parameters)

# Show results
if ids is not None and len(ids) > 0:
    print(f"✅ Detected Marker ID(s): {ids.flatten().tolist()}")
    cv2.aruco.drawDetectedMarkers(image, corners, ids)
else:
    print("❌ No marker detected.")

# Show both grayscale and result
cv2.imshow("Grayscale Input", gray)
cv2.imshow("Detected Marker", image)
cv2.waitKey(0)
cv2.destroyAllWindows()
