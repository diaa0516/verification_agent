import sys
sys.path.insert(0, '.')

from app.services.normalization_service import NormalizationService
from app.services.preprocessing_service import PreprocessingService
from app.services.ocr_service import OCRService
from app.services.classification_service import ClassificationService

file_path = 'storage/uploads/3e8ea6f5-c9c6-4c75-ab18-aa2258488bce.jpeg'

norm = NormalizationService.normalize_document(file_path)
prep = PreprocessingService.preprocess_document(norm['normalized_pages'])
ocr  = OCRService.extract_text(prep['processed_pages'])
text = ocr['extracted_text']

print('=== OCR LINES ===')
print(text)
print('=================')

doc_type = ClassificationService.classify(text)
print('\nDocument Type:', doc_type)
