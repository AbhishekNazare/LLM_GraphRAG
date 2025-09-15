from .ner import BiomedicalNER
from .linker import EntityLinker
from .sparql_client import SparqlClient
from ..services.logging_service import log_service

class GraphRAGRetriever:
    def __init__(self):
        self.ner = BiomedicalNER()
        self.linker = EntityLinker()
        self.sparql = SparqlClient()

    def retrieve(self, query: str, request_id=""):
        # Step 1: Extract entities
        entities = self.ner.extract(query, request_id)

        # Step 2: Map to URIs
        uris = [self.linker.map(e, request_id) for e in entities if e]

        # Step 3: Query triple store
        triples = []
        for uri in uris:
            if uri:
                triples += self.sparql.get_subgraph(uri, request_id)

        # Step 4: Convert triples to text
        facts = self.graph_to_text(triples, request_id)
        return facts

    def graph_to_text(self, triples, request_id=""):
        sentences = [f"{s} {p} {o}" for (s, p, o) in triples]
        log_service.log(request_id, "GraphToText", triples, sentences)
        return sentences
