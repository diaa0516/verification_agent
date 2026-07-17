import sys
sys.path.insert(0, '.')

from app.services.normalization_service import NormalizationService
from app.services.preprocessing_service import PreprocessingService
from app.services.ocr_service import OCRService
from app.services.classification_service import ClassificationService
from app.services.field_extraction_service import FieldExtractionService
from app.services.verification_service import VerificationService

file_path = 'storage/uploads/6cbc6100-e95d-4aa6-8f2d-ef4afc0ffee8.jpeg'

norm = NormalizationService.normalize_document(file_path)
prep = PreprocessingService.preprocess_document(norm['normalized_pages'])
ocr  = OCRService.extract_text(prep['processed_pages'])
text = ocr['extracted_text']

print('=== OCR LINES ===')
for i, l in enumerate(text.splitlines()):
    if l.strip():
        print(f'{i:2}: {repr(l)}')

doc_type = ClassificationService.classify(text)
print('\nDocument Type:', doc_type)

svc = FieldExtractionService()
fields = svc.extract_fields(doc_type, text)['extracted_fields']
print('\nExtracted Fields:')
for k, v in fields.items():
    if not k.startswith('mrz_line'):
        print(f'  {k}: {v}')

print('\nVerification:')
ver = VerificationService.verify(doc_type, fields)
for check, r in ver.get('verification_details', {}).items():
    sym = 'PASS' if r['passed'] else 'FAIL'
    print(f'  [{sym}] {check}: {r["detail"]}')
print('\n  Overall:', ver.get('overall_valid'), '| Confidence:', ver.get('confidence'))
