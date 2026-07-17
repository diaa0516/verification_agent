import os
import sys
sys.path.insert(0, '.')

from app.services.normalization_service import NormalizationService
from app.services.preprocessing_service import PreprocessingService
from app.services.ocr_service import OCRService
from app.services.classification_service import ClassificationService
from app.services.field_extraction_service import FieldExtractionService
from app.services.verification_service import VerificationService

uploads_dir = 'storage/uploads'
files = [os.path.join(uploads_dir, f) for f in os.listdir(uploads_dir) if f.lower().endswith(('.jpeg', '.jpg', '.png'))]
files.sort(key=lambda x: os.path.getmtime(x), reverse=True)

svc = FieldExtractionService()

for f in files[:15]:
    print('='*60)
    print(f"FILE: {f}")
    try:
        norm = NormalizationService.normalize_document(f)
        prep = PreprocessingService.preprocess_document(norm['normalized_pages'])
        ocr  = OCRService.extract_text(prep['processed_pages'])
        text = ocr['extracted_text']
        
        doc_type = ClassificationService.classify(text)
        print('Document Type:', doc_type)
        
        fields = svc.extract_fields(doc_type, text)['extracted_fields']
        print('Extracted Fields:')
        for k, v in fields.items():
            if not k.startswith('mrz_line'):
                print(f'  {k}: {v}')
        
        ver = VerificationService.verify(doc_type, fields)
        print('Verification Details:')
        for check, r in ver.get('verification_details', {}).items():
            sym = 'PASS' if r['passed'] else 'FAIL'
            print(f'  [{sym}] {check}: {r["detail"]}')
        print('Overall:', ver.get('overall_valid'))
    except Exception as e:
        print("ERROR:", e)
