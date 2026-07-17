import sys
import os
import cv2

# Add the project root to path
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.services.normalization_service import NormalizationService
from app.services.preprocessing_service import PreprocessingService

def detect_faces(image_path, scaleFactor=1.1, minNeighbors=5, minSize=(30, 30)):
    face_cascade = cv2.CascadeClassifier(cv2.data.haarcascades + "haarcascade_frontalface_default.xml")
    img = cv2.imread(image_path)
    if img is None:
        print(f"Error: Could not load {image_path}")
        return 0
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)
    gray_eq = cv2.equalizeHist(gray)
    faces = face_cascade.detectMultiScale(
        gray_eq,
        scaleFactor=scaleFactor,
        minNeighbors=minNeighbors,
        minSize=minSize
    )
    return len(faces)

if __name__ == "__main__":
    orig_path = "government_test_assets/aadhaar/images/aadhaar_0000.png"
    
    # Run normalization
    print("Normalizing...")
    norm_res = NormalizationService.normalize_document(orig_path)
    norm_path = norm_res["normalized_pages"][0]["normalized_path"]
    
    # Run preprocessing
    print("Preprocessing...")
    prep_res = PreprocessingService.preprocess_document(norm_res["normalized_pages"])
    prep_path = prep_res["processed_pages"][0]["processed_path"]
    
    print("\nHAAR DEFAULT (scaleFactor=1.1, minNeighbors=5):")
    print(f"Original image:     {detect_faces(orig_path)}")
    print(f"Normalized image:   {detect_faces(norm_path)}")
    print(f"Preprocessed image: {detect_faces(prep_path)}")
    
    print("\nHAAR SENSITIVE (scaleFactor=1.05, minNeighbors=3):")
    print(f"Original image:     {detect_faces(orig_path, 1.05, 3)}")
    print(f"Normalized image:   {detect_faces(norm_path, 1.05, 3)}")
    print(f"Preprocessed image: {detect_faces(prep_path, 1.05, 3)}")
