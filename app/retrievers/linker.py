import os
import json
from ..services.logging_service import log_service

class EntityLinker:
    def __init__(self, mapping_file="ontology_labels.json"):
        if os.path.exists(mapping_file):
            with open(mapping_file, "r") as f:
                self.label_map = json.load(f)
        else:
            # fallback dictionary
            self.label_map = {
                "periodontal disease": "OHD:000123",
                "diabetes": "SNOMED:111111",
                "scaling and root planing": "OHD:0002345"
            }

    def map(self, entity: str, request_id=""):
        uri = self.label_map.get(entity.lower(), None)
        log_service.log(request_id, "EntityLinking", entity, uri)
        return uri
