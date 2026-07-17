import sys, os
sys.path.insert(0, os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.services.ocr_service import OCRService
import cv2

ocr = OCRService()
import glob
files = glob.glob("storage/processed/*.png")
if files:
    # Sort files by modification time descending
    files.sort(key=os.path.getmtime, reverse=True)
    for f in files[:3]:
        print("File:", f)
        res = ocr.extract_text([{"processed_path": f}])
        print("--- RAW TEXT ---")
        print(res)
        print("----------------\n")
else:
    print("No files in storage/processed/")
