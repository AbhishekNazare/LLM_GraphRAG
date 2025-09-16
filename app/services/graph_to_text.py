# app/services/graph_to_text.py

from app.services.logging_service import log_service
from app.retrievers.linker import EntityLinker

class GraphToText:
    def __init__(self):
        self.linker = EntityLinker()

    def convert(self, triples, request_id=""):
        """
        Convert triples (head, relation, tail) into natural language sentences.
        If already strings, just return them.
        """
        sentences = []

        # Check if input looks like triples or plain strings
        if all(isinstance(t, tuple) and len(t) == 3 for t in triples):
            for head, relation, tail in triples:
                head_label = self._label(head)
                tail_label = self._label(tail)
                sentence = f"{head_label} {relation.replace('_', ' ')} {tail_label}"
                sentences.append(sentence)
        else:
            # Already strings, just forward them
            sentences = [str(t) for t in triples]

        log_service.log(request_id, "GraphToText", triples, sentences)
        return sentences

    def _label(self, uri: str) -> str:
        """Try mapping URI to a label, else return URI itself."""
        for k, v in self.linker.label_map.items():
            if v.lower() == uri.lower():
                return k
        return uri


# Global instance
graph_to_text = GraphToText()
