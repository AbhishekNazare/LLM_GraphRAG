# import requests
# from ..services.logging_service import log_service

# class SparqlClient:
#     def __init__(self, endpoint="http://localhost:9999/blazegraph/sparql"):
#         self.endpoint = endpoint

#     def get_subgraph(self, uri: str, request_id=""):
#         q = f"""
#         SELECT ?s ?p ?o WHERE {{
#             {{ <{uri}> ?p ?o }} UNION {{ ?s ?p <{uri}> }}
#         }} LIMIT 50
#         """
#         r = requests.get(self.endpoint, params={"query": q, "format": "json"})
#         data = r.json()["results"]["bindings"]
#         triples = [
#             (
#                 d.get("s", {}).get("value", uri),
#                 d["p"]["value"],
#                 d.get("o", {}).get("value", uri)
#             )
#             for d in data
#         ]
#         log_service.log(request_id, "SPARQL", q, triples)
#         return triples


from ..services.logging_service import log_service

class SparqlClient:
    def __init__(self, endpoint=None, mock=True):
        """
        :param endpoint: SPARQL endpoint (use if mock=False)
        :param mock: if True, return static triples instead of hitting Blazegraph
        """
        self.endpoint = endpoint or "http://localhost:9999/blazegraph/sparql"
        self.mock = mock

    def get_subgraph(self, uri: str, request_id=""):
        if self.mock:
            # 🔹 Mock triples for development
            triples = [
                (uri, "treated_by", "OHD:0002345"),
                (uri, "risk_factor", "OHD:0004567"),
                (uri, "contraindicated_with", "SNOMED:222222")
            ]
            log_service.log(request_id, "SPARQL-MOCK", uri, triples)
            return triples

        # 🔹 Real SPARQL call (requires Blazegraph running)
        import requests
        q = f"""
        SELECT ?s ?p ?o WHERE {{
            {{ <{uri}> ?p ?o }} UNION {{ ?s ?p <{uri}> }}
        }} LIMIT 50
        """
        r = requests.get(self.endpoint, params={"query": q, "format": "json"})
        data = r.json()["results"]["bindings"]
        triples = [
            (
                d.get("s", {}).get("value", uri),
                d["p"]["value"],
                d.get("o", {}).get("value", uri),
            )
            for d in data
        ]
        log_service.log(request_id, "SPARQL", q, triples)
        return triples
