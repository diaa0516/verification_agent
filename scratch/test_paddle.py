import time
import os
os.environ["FLAGS_use_pir_api"] = "0"
os.environ["FLAGS_enable_pir_api"] = "0"

print("Starting PaddleOCR init...")
start = time.time()
from paddleocr import PaddleOCR
ocr_engine = PaddleOCR(
    use_angle_cls=False,
    lang="en",
    enable_mkldnn=False,
)
print(f"Done in {time.time() - start:.2f} seconds")
