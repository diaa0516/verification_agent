import sys
sys.path.insert(0, '.')

from app.services.normalization_service import NormalizationService
from app.services.preprocessing_service import PreprocessingService
from app.services.ocr_service import OCRService
from app.services.classification_service import ClassificationService
from app.services.field_extraction_service import FieldExtractionService
from app.services.verification_service import VerificationService

file_path = 'storage/uploads/bb826b61-7c47-4e1e-9eb3-54f8d2cf025d.jpeg'
norm_res = NormalizationService.normalize_document(file_path)
prep_res = PreprocessingService.preprocess_document(norm_res['normalized_pages'])
ocr_res = OCRService.extract_text(prep_res['processed_pages'])
raw_text = ocr_res['extracted_text']

print('=== OCR LINES ===')
for i, line in enumerate(raw_text.splitlines()):
    if line.strip():
        print(f'{i:2d}: {repr(line)}')

doc_type = ClassificationService.classify(raw_text)
print('\nDocument Type:', doc_type)

svc = FieldExtractionService()
fields = svc.extract_fields(doc_type, raw_text)['extracted_fields']
print('\nExtracted Fields:')
for k, v in fields.items():
    print(f'  {k}: {v}')

print('\nVerification:')
ver = VerificationService.verify(doc_type, fields)
for check, result in ver.get('verification_details', {}).items():
    status = 'PASS' if result['passed'] else 'FAIL'
    print(f'  [{status}] {check}: {result["detail"]}')
print('  Overall:', ver.get('overall_valid'), '| Confidence:', ver.get('confidence'))
