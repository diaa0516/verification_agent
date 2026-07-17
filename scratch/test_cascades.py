import sys
import os
import cv2

CASCADES = {
    "default": "haarcascade_frontalface_default.xml",
    "alt": "haarcascade_frontalface_alt.xml",
    "alt2": "haarcascade_frontalface_alt2.xml"
}

def test_combination(image_path):
    print(f"\nImage: {image_path}")
    img = cv2.imread(image_path)
    if img is None:
        print("  Failed to load image")
        return
        
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray_eq = cv2.equalizeHist(gray)
    
    for name, xml_name in CASCADES.items():
        xml_path = cv2.data.haarcascades + xml_name
        cascade = cv2.CascadeClassifier(xml_path)
        
        # Test scaleFactor=1.05 with minNeighbors in [3, 4, 5]
        for minN in [3, 4]:
            faces = cascade.detectMultiScale(gray, scaleFactor=1.05, minNeighbors=minN, minSize=(20, 20))
            faces_eq = cascade.detectMultiScale(gray_eq, scaleFactor=1.05, minNeighbors=minN, minSize=(20, 20))
            print(f"  {name:<8} (minNeighbors={minN}): Normal={len(faces)} | Equalized={len(faces_eq)}")

if __name__ == "__main__":
    test_combination("government_test_assets/aadhaar/images/aadhaar_0000.png")
    test_combination("government_test_assets/pan/images/pan_0000.png")
    test_combination("government_test_assets/passport/images/passport_0000.png")
