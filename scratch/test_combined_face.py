import sys
import os
import cv2

def detect_face_robust(image_path):
    img = cv2.imread(image_path)
    if img is None:
        return 0, []
        
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray_eq = cv2.equalizeHist(gray)
    
    cascade_path = cv2.data.haarcascades + "haarcascade_frontalface_alt2.xml"
    cascade = cv2.CascadeClassifier(cascade_path)
    
    # Define detection presets (scaleFactor, minNeighbors, minSize, use_equalized)
    presets = [
        (1.1, 4, (24, 24), True),
        (1.1, 4, (24, 24), False),
        (1.05, 3, (20, 20), True),
        (1.05, 3, (20, 20), False),
        (1.05, 2, (20, 20), True)
    ]
    
    for i, (scale, neighbors, size, eq) in enumerate(presets):
        target_img = gray_eq if eq else gray
        faces = cascade.detectMultiScale(
            target_img,
            scaleFactor=scale,
            minNeighbors=neighbors,
            minSize=size
        )
        if faces is not None and len(faces) > 0:
            print(f"  Detected using Preset {i+1} (scale={scale}, neighbors={neighbors}, size={size}, eq={eq})")
            return len(faces), faces.tolist()
            
    return 0, []

if __name__ == "__main__":
    images = [
        "government_test_assets/aadhaar/images/aadhaar_0000.png",
        "government_test_assets/pan/images/pan_0000.png",
        "government_test_assets/passport/images/passport_0000.png"
    ]
    for img_path in images:
        print(f"\nTesting {img_path}:")
        count, boxes = detect_face_robust(img_path)
        print(f"Result: {count} face(s) found. Boxes: {boxes}")
