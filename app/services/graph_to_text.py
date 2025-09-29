# app/services/graph_to_text.py

from app.services.logging_service import log_service
from app.retrievers.linker import EntityLinker

linker = EntityLinker()

class GraphToText:
    def convert(self, triples, request_id=""):
        """
        Convert ontology triples into natural language text.
        Uses EntityLinker to resolve IDs → human-readable labels.
        """
        text_facts = []
        for triple in triples:
            if not isinstance(triple, (list, tuple)) or len(triple) != 3:
                log_service.log(request_id, "GraphToText-Error", triples, f"Malformed triple: {triple}")
                continue  # or raise an error
            head, relation, tail = triple
            head_label = linker.label(head)
            tail_label = linker.label(tail)

            # turn relation into nicer English
            if relation == "treated_by":
                sentence = f"{head_label} is treated by {tail_label}"
            elif relation == "risk_factor":
                sentence = f"{head_label} has risk factor {tail_label}"
            elif relation == "contraindicated_with":
                sentence = f"{head_label} is contraindicated with {tail_label}"
            else:
                sentence = f"{head_label} {relation} {tail_label}"

            text_facts.append(sentence)

        # log both raw and converted
        log_service.log(request_id, "GraphToText", triples, text_facts)
        return text_facts


graph_to_text = GraphToText()
