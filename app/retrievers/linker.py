import os
import json
from difflib import get_close_matches
from ..services.logging_service import log_service

class EntityLinker:
    def __init__(self, mapping_file="ontology_labels.json"):
        if os.path.exists(mapping_file):
            with open(mapping_file, "r") as f:
                self.label_map = json.load(f)
        else:
            # fallback dictionary (extend as needed)
            self.label_map = {
                "periodontal disease": "OHD:000123",
                "diabetes": "SNOMED:111111",
                "fracture": "OHD:000999",
                "bone fracture": "OHD:000999",
                "broken bone": "OHD:000999",
                "scaling and root planing": "OHD:0002345",
                "cast treatment": "OHD:0002345",
                "osteoporosis": "OHD:0004567",
                "anticoagulant medication": "SNOMED:222222"
            }

        # Build reverse map (ID → label) for GraphToText
        self.id_map = {}
        for label, uri in self.label_map.items():
            self.id_map.setdefault(uri.lower(), label)

    def map(self, entity: str, request_id=""):
        entity = entity.lower().strip()

        # 1️⃣ Exact dictionary match
        if entity in self.label_map:
            uri = self.label_map[entity]
        else:
            # 2️⃣ Fuzzy match against known labels
            match = get_close_matches(entity, self.label_map.keys(), n=1, cutoff=0.8)
            uri = self.label_map[match[0]] if match else None

        # 3️⃣ Log the mapping
        log_service.log(request_id, "EntityLinking", entity, uri)
        return uri

    def label(self, uri: str) -> str:
        """Convert ontology ID → human-readable label if available"""
        if not uri:
            return uri
        return self.id_map.get(uri.lower().strip(), uri)
