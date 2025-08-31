import cv2
import os

# Directory to save generated markers
output_dir = "generated_markers"
os.makedirs(output_dir, exist_ok=True)

# Use 4x4_50 dictionary (50 unique markers)
aruco_dict = cv2.aruco.getPredefinedDictionary(cv2.aruco.DICT_4X4_50)

# Marker IDs to generate
marker_ids = [0, 1, 2, 3]

# Size of each marker in pixels
marker_size = 500

for marker_id in marker_ids:
    img = cv2.aruco.drawMarker(aruco_dict, marker_id, marker_size)
    filename = f"{output_dir}/marker_{marker_id}.png"
    cv2.imwrite(filename, img)
    print(f"✅ Saved marker ID {marker_id} to {filename}")

print("🎉 All markers generated.")
