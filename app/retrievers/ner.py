from transformers import pipeline
from ..services.logging_service import log_service

class BiomedicalNER:
    def __init__(self):
        # Load a biomedical NER model
        self.ner = pipeline(
            "ner",
            model="d4data/biomedical-ner-all",
            aggregation_strategy="simple"
        )

    def extract(self, text: str, request_id=""):
        ents = self.ner(text)
        results = [e["word"] for e in ents]
        log_service.log(request_id, "NER", text, results)
        return results
